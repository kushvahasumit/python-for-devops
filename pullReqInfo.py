# Get pull req info from github api
import requests

response = requests.get("https://api.github.com/repos/kubernetes/kubernetes/pulls")

format = response.json()

users = {}

for pr in format:
    username = pr["user"]["login"]

    if username in users:
        users[username] += 1
    else:
        users[username] = 1

print(users)