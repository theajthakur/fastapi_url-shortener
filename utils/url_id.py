import random
import string

def Generate_id():
    chars = string.ascii_letters + string.digits  # a-zA-Z0-9
    random_id = ''.join(random.choices(chars, k=5))
    return random_id