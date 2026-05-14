import csv
import os
import hashlib

FILE = "users.csv"
HEADERS = ["name", "email", "password"]

def hash_password(password):
    return hashlib.sha256(password.strip().encode()).hexdigest()

def create_csv():
    if not os.path.exists(FILE):
        with open(FILE, "w", newline="") as f:
            writer = csv.writer(f)
            writer.writerow(HEADERS)

def register_user(name, email, password):
    create_csv()

    email = email.strip()
    password = hash_password(password)

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("email") == email:
                return False

    with open(FILE, "a", newline="") as f:
        writer = csv.writer(f)
        writer.writerow([name.strip(), email, password])

    return True

def login_user(email, password):
    create_csv()

    email = email.strip()
    password = hash_password(password)

    with open(FILE, "r") as f:
        reader = csv.DictReader(f)
        for row in reader:
            if row.get("email") == email and row.get("password") == password:
                return row.get("name")

    return False