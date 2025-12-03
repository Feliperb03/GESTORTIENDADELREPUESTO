import os
import sys
# Ensure project root is on sys.path so Python can import gestion_360
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_360.settings')
import django
django.setup()
from django.contrib.auth import get_user_model, authenticate

User = get_user_model()

username = 'bodega_user'
newpass = 'NewBodega123!'

u = User.objects.filter(username=username).first()
if not u:
    print('Usuario no encontrado:', username)
else:
    u.set_password(newpass)
    u.save()
    print('Contraseña actualizada para', username)
    a = authenticate(username=username, password=newpass)
    print('authenticate returned:', bool(a), repr(a))
