from django.contrib.auth import get_user_model, authenticate


def run():
    User = get_user_model()
    username = 'admin'
    email = 'admin@example.com'
    desired_password = 'Admin123!'

    u = User.objects.filter(username=username).first()
    if not u:
        u = User.objects.create_user(username, email, desired_password)
        u.is_staff = True
        u.is_superuser = True
        u.save()
        print('created admin user')
    else:
        print('admin exists (is_superuser=%s, is_staff=%s)' % (u.is_superuser, u.is_staff))

    # Try to authenticate with the desired password
    a = authenticate(username=username, password=desired_password)
    if a:
        print('authenticate: OK with desired password')
    else:
        print('authenticate: FAILED, resetting password to desired one and retrying...')
        u.set_password(desired_password)
        u.save()
        a2 = authenticate(username=username, password=desired_password)
        print('authenticate after reset:', 'OK' if a2 else 'FAILED')

    # Print basic info
    u = User.objects.get(username=username)
    print('username:', u.username)
    print('email:', u.email)
    print('is_superuser:', u.is_superuser)
    print('is_staff:', u.is_staff)
    groups = [g.name for g in u.groups.all()]
    print('groups:', groups)


if __name__ == '__main__':
    run()
import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gestion_360.settings')
django.setup()

from django.contrib.auth import get_user_model, authenticate
U = get_user_model()

try:
    u = U.objects.get(username='admin')
    print('FOUND', u.username, u.email, 'is_superuser='+str(u.is_superuser), 'is_staff='+str(u.is_staff))
    a = authenticate(username='admin', password='Admin123!')
    print('AUTH_CHECK', 'ok' if a else 'fail')
    if not a:
        u.set_password('Admin123!')
        u.save()
        a2 = authenticate(username='admin', password='Admin123!')
        print('RESET_PASSWORD', 'ok' if a2 else 'fail')
except U.DoesNotExist:
    print('NOT_FOUND')
    u = U.objects.create_superuser('admin', 'admin@example.com', 'Admin123!')
    print('CREATED superuser admin with password Admin123!')
    a = authenticate(username='admin', password='Admin123!')
    print('AUTH_CHECK', 'ok' if a else 'fail')
