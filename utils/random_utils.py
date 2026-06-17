import random
import string


def generate_assignment_code():

    chars = string.ascii_uppercase + string.digits

    code = ""

    for i in range(4):
        code += random.choice(chars)


    return "PY-" + code