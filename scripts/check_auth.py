import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_360.settings')
django.setup()

from django.contrib.auth import authenticate, get_user_model

User = get_user_model()

email = 'bodega@example.com'
username = 'bodega_user'
passwords = [
    'AutoNewBodega123!',
    'AutoNewBodega123',
    'NewBodega123!',
    'Bodega123!',
]

print('Looking up user by email...')
try:
    u = User.objects.get(email=email)
    print('Found user:', u.username, 'is_active=', u.is_active)
except User.DoesNotExist:
    print('No user with email', email)
    u = None

for pwd in passwords:
    print('\nTrying authenticate with username=email, password=', pwd)
    user = authenticate(username=email, password=pwd)
    print('Result:', user)

    print('Trying authenticate with username=username, password=', pwd)
    user2 = authenticate(username=username, password=pwd)
    print('Result:', user2)

print('\nDone')
