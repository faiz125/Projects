import json, os

FILE = "data.json"

def load():
    if os.path.exists(FILE) and os.path.getsize(FILE) > 0:
        with open(FILE) as f:
            return json.load(f)
    return {"items": {}, "sales": []}

def save(db):
    with open(FILE, "w") as f:
        json.dump(db, f, indent=2)

def add_item(db, name, price, qty):
    db["items"][name] = {"price": price, "qty": qty}
    save(db)

def sell(db, name, how_many):
    # 1. if the name isn't in db["items"], return False
    if name not in db["items"]:
        return False

    # 2. if there isn't enough qty, return False
    item = db["items"][name]
    if item["qty"] < how_many:
        return False

    # 3. subtract how_many from qty
    item["qty"] -= how_many

    # 4. append the name, how_many and total to db["sales"]
    db["sales"].append({
        "name": name,
        "qty": how_many,
        "total": item["price"] * how_many
    })

    # 5. save, then return True
    save(db)
    return True