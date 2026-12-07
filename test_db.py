from db import fetch_one

user = fetch_one(
    "SELECT * FROM users WHERE account_number=%s",
    ("100001",)
)

print(user)