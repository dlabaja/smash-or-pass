# dělá si automaticky salt a nemusím ho ukládat, docela epik
from werkzeug.security import generate_password_hash, check_password_hash


def hash_str(text):
    return generate_password_hash(text)


def check_hash(text, hashed_text):
    return check_password_hash(hashed_text, text)
