"""
URL configuration for gestion_360 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from gestor import views
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.mostrarLogin),
    path('login/', views.mostrarLogin, name="login"),
    path('main/', views.mostraMain, name="main"),
    path('registrarProducto/', views.mostrarRegistrarProducto, name="registrarProducto"),
    path("registrarProducto/nuevo/", views.registrar_producto_view, name="registrarProducto"),
    path('Kardex/', views.mostrarKardex, name="kardex"),
    path('empleados/', views.mostrarEmpleados, name="empleados"),
    path('historial/', views.mostrarHistorial, name="historial"),
    path('reportes/', views.mostrarReportes, name="reportes"),
    path('proveedores/', views.mostrarProveedores, name="proveedores"),
    path('reportes/generar/', views.generar_reporte_view, name='generar_reporte'),
    
    

]
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)

