import secrets
import string

def Generate_id(length:int=5):
    chars = string.ascii_letters + string.digits  # a-zA-Z0-9
    return ''.join(secrets.choice(chars)for _ in range(length))