create table file (
    id uuid primary key default gen_random_uuid(),
    filename text not null,
    -- object key in the MinIO/S3 bucket (the file's path within the dropped folder)
    s3_key text not null
);
