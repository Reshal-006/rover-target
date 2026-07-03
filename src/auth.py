def get_user(username):
    users = {
        'alice': {
            'password': 'secret123'
        }
    }
    return users.get(username)


def authenticate_user(username, password):
    user = get_user(username)

    # BUG: crashes with KeyError if user is None
    if user['password'] == password:
        return 'Login successful'

    return 'Invalid credentials'
