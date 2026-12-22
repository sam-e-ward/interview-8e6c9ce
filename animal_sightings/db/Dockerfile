FROM postgres:latest
ENV POSTGRES_PASSWORD=animal
ENV POSTGRES_USER=animal
ENV POSTGRES_DB=animal
COPY create_fixtures.sql /docker-entrypoint-initdb.d/create_fixtures.sql
