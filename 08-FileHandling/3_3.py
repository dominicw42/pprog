import re
username = input('Enter username: ')
password = input('Enter password: ')
if re.match(r'^[a-z]{6,}$', username) and re.match(r'^[A-Za-z0-9_]{8,}$', password):
    print('Valid username and password.')
else:
    print('Invalid username or password.')
