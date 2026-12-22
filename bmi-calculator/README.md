# BMI Calculator

React dev server with hot reloading: edits to `src/` and `public/` show up
automatically. Open http://localhost:3000.

```
docker compose up --build
```

Equivalent plain docker commands:

```
docker build -t bmi-calculator .
docker run --rm -p 3000:3000 -v "$PWD/src:/app/src" -v "$PWD/public:/app/public" bmi-calculator
```

Stop with Ctrl-C.
