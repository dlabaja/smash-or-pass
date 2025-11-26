# dělá si automaticky salt a nemusím ho ukládat, docela epik
from werkzeug.security import generate_password_hash, check_password_hash


def hash_str(text: str):
    return generate_password_hash(text)


def check_hash(hashed_text: str, text: str):
    return check_password_hash(hashed_text, text)
