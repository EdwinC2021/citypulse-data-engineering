import requests
import json
import pathlib

API_URL = "https://boards-api.greenhouse.io/v1/boards/prove/jobs?content=true"
try:
    response = requests.get(API_URL, timeout=(5, 30))
except requests.exceptions.Timeout:
    raise
    
response.raise_for_status()

data = response.json()

FIXTURE_PATH = pathlib.Path("tests/fixtures/JokoTolulope/greenhouse.json")

print(FIXTURE_PATH.parent.exists())

with FIXTURE_PATH.open("w", encoding = "utf-8") as file:
    file.write(response.text)

print(FIXTURE_PATH.exists())

print(data["jobs"][0].keys())
print(type(data["jobs"][0]))
print(type(data["jobs"]))
print(data.keys())
print(type(data))

print(response.status_code)
print(len(response.text))

saved_data = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
print(len(saved_data["jobs"]))
print(saved_data == data)