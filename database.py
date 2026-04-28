import os
import json

DB_PATH = "database"

def load_database():
    db = {}

    if not os.path.exists(DB_PATH):
        os.makedirs(DB_PATH)

    for file in os.listdir(DB_PATH):
        if file.endswith(".json"):
            path = os.path.join(DB_PATH, file)

            with open(path, "r", encoding="utf-8") as f:
                db[file.replace(".json", "")] = json.load(f)

    return db


def compare_mods(mods, db):
    total_keys = 0
    translated = 0
    missing = 0

    for jar in mods:
        modid = os.path.basename(jar).split("-")[0]

        if modid in db:
            translated += len(db[modid])
        else:
            missing += 1

    return {
        "translated": translated,
        "missing": missing
    }
