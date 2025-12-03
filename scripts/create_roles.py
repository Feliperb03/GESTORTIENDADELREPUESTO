from django.contrib.auth.models import Group, User

g1, created = Group.objects.get_or_create(name='encargado_bodega')
g2, created2 = Group.objects.get_or_create(name='admin_seguridad')
print('groups:', g1.name, g2.name)

u = User.objects.filter(username='bodega_user').first()
if not u:
    u = User.objects.create_user('bodega_user', 'bodega@example.com', 'Bodega123!')
    u.is_staff = False
    u.save()
    u.groups.add(g1)
    print('created bodega_user')
else:
    print('bodega_user exists')

v = User.objects.filter(username='segadmin').first()
if not v:
    v = User.objects.create_user('segadmin', 'seg@example.com', 'SegAdmin123!')
    v.is_staff = False
    v.save()
    v.groups.add(g2)
    print('created segadmin')
else:
    print('segadmin exists')
