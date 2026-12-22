const express = require("express");
const { Pool } = require("pg");

const connection = "postgresql://animal:animal@db:5432/animal";
const db = new Pool({ connectionString: connection });

const app = express();

app.get("/get_animal_sightings", async (req, res) => {
    const locations = [req.query.locations ?? []].flat();

    const animalsFound = [];

    for (const loc of locations) {
        const animals = await dbQueryAnimalsAtLocation(loc);
        for (const animal of animals) {
            const alreadyFound = animalsFound.filter((a) => a === animal).length > 0;
            if (!alreadyFound) {
                animalsFound.push(animal);
            }
        }
    }

    res.json({ status: "ok", animals: animalsFound });
});

async function dbQueryAnimalsAtLocation(location) {
    const animals = await db.query(
        `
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
                    and sighting.location = $1
            )
        `,
        [location],
    );
    return animals.rows.map((a) => a.name);
}

app.listen(5000, "0.0.0.0");
