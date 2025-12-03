import os
import django
os.environ.setdefault('DJANGO_SETTINGS_MODULE','gestion_360.settings')
django.setup()
from gestor.models import EmpleadoProfile
print('EmpleadoProfile count:', EmpleadoProfile.objects.count())
