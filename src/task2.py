# Week 2 Assessment - Task 2
import csv
import json
import os
import requests
from dotenv import load_dotenv

# 1. read employees.csv, write employees.json and high_earners.csv
employees = []
with open("employees.csv", "r") as f:
    for row in csv.DictReader(f):
        row["id"] = int(row["id"])
        row["salary"] = int(row["salary"])
        employees.append(row)

with open("employees.json", "w") as f:
    json.dump(employees, f, indent = 2)

high_earners = [e for e in employees if e["salary"] > 50000]

with open("high_earners.csv", "w", newline = "") as f:
    writer = csv.DictWriter(f, fieldnames = ["id", "name", "department", "salary", "city"])
    writer.writeheader()
    writer.writerows(high_earners)

print("Rows read :", len(employees), "| High earners :", len(high_earners))

# 2. load API_KEY from .env
load_dotenv()
api_key = os.getenv("API_KEY")
print("API key loaded :", api_key is not None)

# 3. API calls with timeout and error handling
url = "https://jsonplaceholder.typicode.com"

def get_data(path):
    try:
        return requests.get(url + path, headers = {"X-API-Key" : api_key}, timeout = 5)
    except requests.exceptions.Timeout:
        print(path, "-> Timeout : please try again")
    except requests.exceptions.ConnectionError:
        print(path, "-> Connection problem : check your internet")
    return None

res = get_data("/users")
if res is not None and res.status_code == 200:
    users = res.json()

    # id, name and email for the first 3 users
    for user in users[:3]:
        print(f"{user['id']} - {user['name']} - {user['email']}")

# 4. nested json with .get() ans save to users.json
    result = []
    for user in users:
        result.append({
            "id" : user.get("id"),
            "name" : user.get("name"),
            "email" : user.get("email"),
            "city" : user.get("address", {}.get("city")),
            "company" : user.get("company", {}).get("name")
        })

    with open("users.json", "w") as f:
        json.dump(result, f, indent = 2)

# a user that does not exist
res = get_data("/users/9999")
if res is not None and res.status_code == 404:
    print("/users/9999 -> 404 Not found")