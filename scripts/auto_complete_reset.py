import os
import sys
import django

# Ensure project root is on sys.path so DJANGO_SETTINGS_MODULE imports
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_360.settings')
django.setup()

from django.contrib.auth import get_user_model
from django.contrib.auth.tokens import default_token_generator
from django.utils.http import urlsafe_base64_encode
from django.utils.encoding import force_bytes
from django.test import Client

EMAIL = 'bodega@example.com'
NEW_PASSWORD = 'AutoNewBodega123!'

User = get_user_model()
try:
    user = User.objects.get(email=EMAIL)
except User.DoesNotExist:
    print('User with email', EMAIL, 'not found')
    raise SystemExit(1)

uid = urlsafe_base64_encode(force_bytes(user.pk))
token = default_token_generator.make_token(user)
path = f'/reset/{uid}/{token}/'

client = Client()
# Ensure requests use a host allowed by settings (the dev server runs on 127.0.0.1:8000)
client.defaults['HTTP_HOST'] = '127.0.0.1:8000'

print('GET', path)
resp = client.get(path, follow=True)
print('GET status:', resp.status_code)
if resp.status_code != 200:
    print('GET did not return form. Response content (truncated):')
    print(resp.content.decode('utf-8')[:2000])
    raise SystemExit(1)

print('POST new password')
resp2 = client.post(path, {'new_password1': NEW_PASSWORD, 'new_password2': NEW_PASSWORD}, follow=True)
print('POST final status:', resp2.status_code)
final_url = resp2.request.get('PATH_INFO', '')
print('Final path after POST:', final_url)
if final_url.endswith('/reset/done/') or 'contraseña' in resp2.content.decode('utf-8'):
    print('Password reset appears successful. New password:', NEW_PASSWORD)
else:
    print('Password reset may have failed. Response snippet:')
    print(resp2.content.decode('utf-8')[:2000])
