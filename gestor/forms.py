# gestor/forms.py
from django import forms
from .models import Producto, Proveedor, Marca


class ProveedorModelChoiceField(forms.ModelChoiceField):
    def label_from_instance(self, obj):
        # Mostrar el RUT en el select
        return obj.rut_pro


class ProductoForm(forms.ModelForm):
    # Campos requeridos según petición del usuario
    nombre = forms.CharField(required=True)
    codigo_barras = forms.CharField(required=True)
    codigo_interno = forms.CharField(required=True)
    # 'cantidad' (stock) must not be editable via the product form; stock is
    # managed exclusively through the kardex. We do not include 'cantidad'
    # as an input field here so POSTs can't change it.
    stock_minimo = forms.IntegerField(required=True, min_value=0)
    # Precios en CLP: pedimos enteros (sin decimales). Usuario puede escribir '9.990' o '9990'
    precio = forms.IntegerField(required=True, min_value=0)
    precio_compra = forms.IntegerField(required=True, min_value=0)
    proveedor = ProveedorModelChoiceField(queryset=Proveedor.objects.filter(activo=True), required=True)
    marca = forms.ModelChoiceField(queryset=Marca.objects.all(), required=False)

    def __init__(self, *args, **kwargs):
        # Normalizar entradas comunes (p.ej. decimales con coma) antes de bind
        data = kwargs.get('data')
        if data:
            data = data.copy()
            for fld in ('precio', 'precio_compra'):
                v = data.get(fld)
                if isinstance(v, str) and v:
                    # Usuarios pueden escribir '9.990' o '9,990' o '9990'.
                    # Normalizar quitando puntos y comas que actúan como separador de miles.
                    cleaned = v.replace('.', '').replace(',', '').replace(' ', '')
                    data[fld] = cleaned
            kwargs['data'] = data
        super().__init__(*args, **kwargs)

    class Meta:
        model = Producto
        fields = [
            "nombre", "descripcion", "codigo_barras", "codigo_interno",
            "stock_minimo", "precio", "precio_compra",
            "categoria", "marca", "proveedor", "fecha_entrada"
        ]
        widgets = {
            "fecha_entrada": forms.DateInput(attrs={"type": "date"}),
        }

from .models import Proveedor


class ProveedorForm(forms.ModelForm):
    class Meta:
        model = Proveedor
        fields = [
            'rut_pro', 'nombre_pro', 'telefono_pro', 'domicilio_fiscal_pro', 'correo_pro', 'direccion_pro'
        ]
        widgets = {
            'rut_pro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '00000000-0'}),
            'nombre_pro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre o Razón Social'}),
            'telefono_pro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56 9 1111 1111'}),
            'domicilio_fiscal_pro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Domicilio Fiscal'}),
            'correo_pro': forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'correo@empresa.cl'}),
            'direccion_pro': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Dirección (Calle, Número, Ciudad)'}),
        }


class EmployeeCreateForm(forms.Form):
    username = forms.CharField(max_length=150, required=True, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'usuario'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'usuario@empresa.com'}))
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Nombre'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Apellido'}))
    telefono = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '+56 9 1111 1111'}))
    direccion = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Calle 123, Comuna'}))
    tipo_doc = forms.ChoiceField(required=False, choices=(('rut','RUT'),('dni','DNI'),('pasaporte','Pasaporte')), widget=forms.Select(attrs={'class':'form-select form-select-sm'}))
    nroDoc = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': '11.111.111-1'}))
    password1 = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Contraseña'}))
    password2 = forms.CharField(required=True, widget=forms.PasswordInput(attrs={'class': 'form-control', 'placeholder': 'Repetir contraseña'}))
    role = forms.ChoiceField(choices=(('encargado_bodega', 'Encargado de bodega'), ('admin_seguridad', 'Administrador de seguridad')), required=True, widget=forms.Select(attrs={'class': 'form-select'}))

    def clean(self):
        cleaned = super().clean()
        p1 = cleaned.get('password1')
        p2 = cleaned.get('password2')
        if p1 and p2 and p1 != p2:
            raise forms.ValidationError('Las contraseñas no coinciden.')
        return cleaned

    def clean_username(self):
        username = self.cleaned_data.get('username')
        from django.contrib.auth import get_user_model
        User = get_user_model()
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError('El nombre de usuario ya existe.')
        return username

    def clean_email(self):
        email = self.cleaned_data.get('email')
        from django.contrib.auth import get_user_model
        User = get_user_model()
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError('El correo ya está en uso.')
        return email


class EmployeeEditForm(forms.Form):
    # Fields allowed to edit for an employee (admin area)
    first_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    last_name = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': 'form-control'}))
    telefono = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    direccion = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    tipo_doc = forms.ChoiceField(required=False, choices=(('rut','RUT'),('dni','DNI'),('pasaporte','Pasaporte')), widget=forms.Select(attrs={'class':'form-select'}))
    nroDoc = forms.CharField(required=False, widget=forms.TextInput(attrs={'class': 'form-control'}))
    role = forms.ChoiceField(choices=(('encargado_bodega', 'Encargado de bodega'), ('admin_seguridad', 'Administrador de seguridad')), required=True, widget=forms.Select(attrs={'class': 'form-select'}))

    def __init__(self, *args, **kwargs):
        self.user_instance = kwargs.pop('user_instance', None)
        super().__init__(*args, **kwargs)

    def clean_email(self):
        email = self.cleaned_data.get('email')
        from django.contrib.auth import get_user_model
        User = get_user_model()
        qs = User.objects.filter(email=email)
        if self.user_instance:
            qs = qs.exclude(pk=self.user_instance.pk)
        if qs.exists():
            raise forms.ValidationError('El correo ya está en uso por otro usuario.')
        return email
