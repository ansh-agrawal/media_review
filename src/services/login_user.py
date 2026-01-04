from ..repositories import user_repository
from ..cache import r

def login_user(email, password):
    user = user_repository.get_user_by_email(email)
    if not user:
        raise Exception("User not found")

    if user[3] != password:
        raise Exception("Invalid password")

    r.set("current_user", user[1])
    print(f"Logged in as {user[2]}")

def get_logged_in_user():
    user_id = r.get("current_user")
    if not user_id:
        raise Exception("No user logged in")
    return int(user_id)

