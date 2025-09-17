import csv
import json
import os

from dotenv import load_dotenv
load_dotenv()

with open(os.getenv("CSV_FILE_PATH"), "r") as f:
    reader = csv.reader(f)
    next(reader)
    books = [{
        "title": row[0],
        "author": row[1],
        "pages": int(row[3]),
        "genre": row[2]
    } for row in reader]

with open(os.getenv("JSON_FILE_PATH"), "r") as f:
    users = [{
        "name": user["name"],
        "gender": user["gender"],
        "address": user["address"],
        "age": user["age"],
        "books": [],
    } for user in json.loads(f.read())]
    n = len(users)

for x, book in enumerate(books): users[x % n]["books"].append(book)

with open(os.getenv("RESULT_FILE_PATH"), "w") as f: f.write(json.dumps(users, indent=4))
