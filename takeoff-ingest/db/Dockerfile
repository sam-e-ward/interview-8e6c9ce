FROM postgres:16
ENV POSTGRES_PASSWORD=takeoff
ENV POSTGRES_USER=takeoff
ENV POSTGRES_DB=takeoff
COPY schema.sql /docker-entrypoint-initdb.d/schema.sql
