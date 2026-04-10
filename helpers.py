import random
import string


def logo_pass_name_random():
    def random_string():
            random_string = f'{random.randint(0, 10000)}{''.join(random.choices(string.ascii_letters, k=10))}'
            return random_string
    
    login = random_string()
    password = random_string()
    first_name = random_string()

    body = {
        "login": login,
        "password": password,
        "firstName": first_name
    }

    return body
