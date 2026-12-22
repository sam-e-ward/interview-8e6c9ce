import mimetypes
import posixpath
import time
import uuid
from urllib.parse import quote

from flask import Flask, Response, abort, jsonify, request, send_from_directory
from minio import Minio
from sqlalchemy import create_engine, text

db = create_engine("postgresql+psycopg2://takeoff:takeoff@db:5432/takeoff")
store = Minio("minio:9000", access_key="minio", secret_key="minio-secret", secure=False)
BUCKET = "files"

app = Flask(__name__, static_folder="static", static_url_path="")


def wait_for_backends():
    """Block until postgres and minio accept connections; create the bucket."""
    for attempt in range(60):
        try:
            with db.connect() as con:
                con.execute(text("select 1"))
            if not store.bucket_exists(BUCKET):
                store.make_bucket(BUCKET)
            return
        except Exception as e:
            print(f"waiting for backends ({attempt}): {e}", flush=True)
            time.sleep(1)
    raise RuntimeError("backends never became available")


def clean_path(raw):
    """Normalise a client-supplied relative path; reject anything that escapes."""
    path = posixpath.normpath((raw or "").replace("\\", "/").lstrip("/"))
    if path in ("", ".") or path.startswith("../") or path == "..":
        return None
    return path


@app.route("/")
def index():
    return send_from_directory("static", "index.html")


@app.route("/api/files", methods=["GET"])
def list_files():
    with db.connect() as con:
        rows = con.execute(
            text(
                """
                select
                    id,
                    filename,
                    s3_key
                from
                    file
                order by
                    s3_key
                """
            )
        )
        files = [{**r._mapping, "id": str(r.id)} for r in rows]
    return jsonify(files=files)


@app.route("/api/files", methods=["POST"])
def upload_file():
    upload = request.files.get("file")
    path = clean_path(request.form.get("path") or (upload.filename if upload else ""))
    if upload is None or path is None:
        abort(400, "need a 'file' and a relative 'path'")

    size = upload.stream.seek(0, 2)
    upload.stream.seek(0)
    store.put_object(BUCKET, path, upload.stream, size)

    file_id = uuid.uuid4()
    with db.begin() as con:
        con.execute(
            text(
                """
                insert into file (
                    id,
                    filename,
                    s3_key
                )
                values (
                    :id,
                    :filename,
                    :s3_key
                )
                """
            ),
            dict(id=file_id, filename=posixpath.basename(path), s3_key=path),
        )
    return jsonify(id=str(file_id), s3_key=path), 201


@app.route("/api/files/<uuid:file_id>/download")
def download_file(file_id):
    with db.connect() as con:
        row = con.execute(
            text(
                """
                select
                    filename,
                    s3_key
                from
                    file
                where
                    id = :id
                """
            ),
            dict(id=file_id),
        ).first()
    if row is None:
        abort(404)
    obj = store.get_object(BUCKET, row.s3_key)
    return Response(
        obj.stream(64 * 1024),
        content_type=mimetypes.guess_type(row.filename)[0] or "application/octet-stream",
        headers={"Content-Disposition": f"inline; filename*=UTF-8''{quote(row.filename)}"},
    )


wait_for_backends()
app.run(host="0.0.0.0", debug=True)
