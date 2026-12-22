from flask import Flask, jsonify, request
from sqlalchemy import create_engine, text

connection = "postgresql://animal:animal@db:5432/animal"
db = create_engine(connection)

app = Flask(__name__)


@app.route("/get_animal_sightings")
def get_animal_sightings():
    locations = request.args.getlist("locations")

    animals_found = []

    for loc in locations:
        animals = db_query_animals_at_location(loc)
        for animal in animals:
            already_found = len([a for a in animals_found if a == animal]) > 0
            if not already_found:
                animals_found.append(animal)

    return jsonify(status="ok", animals=animals_found)


def db_query_animals_at_location(location):
    with db.connect() as con:
        animals = con.execute(
            text(
                """
                select
                    name
                from
                    animal
                where
                    exists (
                        select
                            sighting.animal
                        from
                            sighting
                        where
                            sighting.animal = animal.name
                            and sighting.location = :location
                    )
                """
            ),
            dict(location=location),
        )
    return [a for a, *_ in animals]


app.run(host="0.0.0.0", debug=True)
