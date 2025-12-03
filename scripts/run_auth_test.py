from django.contrib.auth import get_user_model, authenticate
from django.contrib.auth.forms import PasswordResetForm

User = get_user_model()
email = 'bodega@example.com'
password = 'Bodega123!'

print('=== BUSCANDO USUARIO POR EMAIL ===')
u = User.objects.filter(email=email).first()
print('Encontrado:', bool(u), '->', getattr(u, 'username', None))

print('\n=== INTENTO DE AUTHENTICATE(username=email) ===')
a = authenticate(username=email, password=password)
print('authenticate(username=email) returned:', repr(a))

print('\n=== INTENTO DE AUTHENTICATE(username=username) ===')
if u:
    b = authenticate(username=u.username, password=password)
    print('authenticate(username=username) returned:', repr(b))
else:
    print('Usuario no encontrado, salto authenticate por username')

print('\n=== GENERAR PASSWORD RESET (imprime email en consola con EMAIL_BACKEND=console) ===')
form = PasswordResetForm({'email': email})
print('form.is_valid():', form.is_valid())
if form.is_valid():
    # request is None when running in manage.py shell; provide domain_override
    form.save(from_email=None, request=None, domain_override='127.0.0.1')
    print('Password reset enviado (console backend).')
else:
    print('No se envió: formulario inválido')

print('\n=== FIN DEL SCRIPT ===')
