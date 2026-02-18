# Skills Test 3rd Quarter
from pyscript import display, document


# ADDED: Function to verify username (must be at least 7 characters)
def username_verification(e):
    document.getElementById('output').innerHTML = ' '

    username = document.getElementById('user').value
    username_length = len(username)

    if username_length < 7:
        display(f'Username needs {7 - username_length} more character/s to continue.', target='output')
    else:
        return(True)

def password_verification(e):
    document.getElementById('output').innerHTML = ' '

    password = document.getElementById('pass').value
    password_length = len(password)
    password_has_number = any(char.isdigit() for char in password)
    password_has_letter = any(char.isalpha() for char in password)

    if password_length < 10:
        display(f'Password needs at least {10 - password_length} more character/s to continue.', target='output')
    elif not password_has_letter:
        display(f'Add at least one letter to your password.', target='output')
    elif not password_has_number:
        display(f'Add at least one number to your password.', target='output')
    else:
        return(True)

def account_creation(e):
    document.getElementById('output').innerHTML = ' '

    if username_verification(e) == True and password_verification(e) == True:
        display(f'Your account has been created! Please close this tab and login again using your credentials.', target='output')
    else:
        display(f'Please try again.', target='output')
