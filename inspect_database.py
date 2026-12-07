import sqlite3

file_name = input("Database file (default database.sqlite): ").strip()
if file_name == "":
    file_name = "database.sqlite"

db = sqlite3.connect(file_name)

print("USERS")
try:
    rows = db.execute("SELECT id, email FROM user").fetchall()
    for row in rows:
        print(row[0], row[1])
except Exception as e:
    print(e)

print("WORKFLOWS")
try:
    rows = db.execute("SELECT id, name, active, nodes FROM workflow_entity").fetchall()
    for row in rows:
        print("ID:", row[0])
        print("Name:", row[1])
        print("Active:", row[2])
except Exception as e:
    print(e)

db.close()
