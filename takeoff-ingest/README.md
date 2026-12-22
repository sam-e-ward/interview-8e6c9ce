# Takeoff ingest

Drop an extracted project folder onto the page. Each file is stored in MinIO
(S3-compatible object store) and gets one row in the Postgres `file` table

```
docker compose up --build -d --wait   # build + start in the background
docker compose up --build             # or: foreground with logs (Ctrl-C to stop)
docker compose logs -f app            # follow app logs
docker compose down
docker compose down -v                # also wipes the db + object store
```

- App: http://localhost:5050
- MinIO console: http://localhost:9001 (`minio` / `minio-secret`), bucket `files`
- Postgres: `docker compose exec db psql postgres://takeoff:takeoff@localhost:5432/takeoff` (or `localhost:5433`, `takeoff` / `takeoff`)

CLI alternative to dropping a folder (run with the stack up, from this directory):

```bash
folder="../Marlowe Leisure Centre (Tender Pack)"   # extracted folder
root="$(cd "$folder" && pwd)"; top="$(basename "$root")"
find "$root" -type f ! -name .DS_Store -print0 | while IFS= read -r -d '' f; do
    curl -sS -F "path=$top/${f#"$root"/}" -F "file=@\"$f\"" http://localhost:5050/api/files
    echo
done
```

The zips in `example-data/` are stored with Git LFS (run `git lfs install` once; a normal clone/pull then fetches them).

## Layout

- `app/app.py` – Flask API (`GET/POST /api/files`, `GET /api/files/<id>/download`)
- `app/static/index.html` – drop zone + file list (vanilla JS)
- `db/schema.sql` – the single `file` table (`id`, `filename`, `s3_key`), run on first start of the db container
- Schema changes need `docker compose down -v` (init SQL only runs on an empty volume).
