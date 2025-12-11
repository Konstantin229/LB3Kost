from werkzeug.security import generate_password_hash, check_password_hash

_users = {}

def init_storage():
    global _users
    _users = {}

def register_user(username: str, password: str) -> bool:
    if username in _users:
        return False
    _users[username] = generate_password_hash(password)
    return True

def verify_user(username: str, password: str) -> bool:
    if username not in _users:
        return False
    return check_password_hash(_users[username], password)

def change_password(username: str, old_password: str, new_password: str) -> bool:
    if not verify_user(username, old_password):
        return False
    _users[username] = generate_password_hash(new_password)
    return True
