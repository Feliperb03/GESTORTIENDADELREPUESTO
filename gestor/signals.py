from django.db.models.signals import post_save, post_delete
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.contrib.auth.signals import user_logged_in, user_logged_out
from .models import Producto, KardexEntry, Marca, Categoria, UserAction
from django.utils import timezone
from datetime import timedelta

User = get_user_model()


def _recent_similar_exists(action, target, object_id, user, window_seconds=2):
    """Return True if a similar UserAction exists within the last `window_seconds` seconds."""
    try:
        now = timezone.now()
        cutoff = now - timedelta(seconds=window_seconds)
        # Ignore user when checking recent similar actions: any user/system action
        # matching action/target/object_id within the window counts as duplicate.
        qs = UserAction.objects.filter(action=action, target=target, timestamp__gte=cutoff)
        if object_id is not None:
            qs = qs.filter(object_id=object_id)
        else:
            qs = qs.filter(object_id__isnull=True)
        return qs.exists()
    except Exception:
        return False


@receiver(post_save, sender=Producto)
def producto_saved(sender, instance, created, **kwargs):
    try:
        action = 'crear_producto' if created else 'editar_producto'
        user = getattr(instance, 'performed_by', None)
        if _recent_similar_exists(action, 'Producto', instance.id, user):
            return
        UserAction.objects.create(user=user, action=action, target='Producto', object_id=instance.id, description=f'Producto {"creado" if created else "editado"}: {instance.nombre}')
    except Exception:
        pass


@receiver(post_delete, sender=Producto)
def producto_deleted(sender, instance, **kwargs):
    try:
        action = 'eliminar_producto'
        user = getattr(instance, 'performed_by', None)
        if _recent_similar_exists(action, 'Producto', instance.id, user):
            return
        UserAction.objects.create(user=user, action=action, target='Producto', object_id=instance.id, description=f'Producto eliminado: {instance.nombre}')
    except Exception:
        pass


@receiver(post_save, sender=KardexEntry)
def kardex_saved(sender, instance, created, **kwargs):
    try:
        if created:
            act = 'kardex_entrada' if instance.tipo == KardexEntry.TIPO_ENTRADA else 'kardex_salida'
            user = getattr(instance, 'performed_by', None)
            if _recent_similar_exists(act, 'KardexEntry', instance.id, user):
                return
            UserAction.objects.create(user=user, action=act, target='KardexEntry', object_id=instance.id, description=f'{instance.tipo} cantidad={instance.cantidad} producto={instance.producto.nombre} motivo={instance.motivo}')
    except Exception:
        pass


@receiver(post_save, sender=Marca)
def marca_saved(sender, instance, created, **kwargs):
    try:
        action = 'crear_marca' if created else 'editar_marca'
        user = getattr(instance, 'performed_by', None)
        if _recent_similar_exists(action, 'Marca', instance.id, user):
            return
        UserAction.objects.create(user=user, action=action, target='Marca', object_id=instance.id, description=f'Marca: {instance.nombre} color={instance.color}')
    except Exception:
        pass


@receiver(post_save, sender=Categoria)
def categoria_saved(sender, instance, created, **kwargs):
    try:
        action = 'crear_categoria' if created else 'editar_categoria'
        user = getattr(instance, 'performed_by', None)
        if _recent_similar_exists(action, 'Categoria', instance.id, user):
            return
        UserAction.objects.create(user=user, action=action, target='Categoria', object_id=instance.id, description=f'Categoria: {instance.nombre} sub={instance.subcategoria}')
    except Exception:
        pass


@receiver(post_save, sender=User)
def user_saved(sender, instance, created, **kwargs):
    try:
        if created:
            action = 'crear_usuario'
            user = instance
            if _recent_similar_exists(action, 'User', instance.id, user):
                return
            UserAction.objects.create(user=instance, action=action, target='User', object_id=instance.id, description=f'Usuario creado: {instance.username}')
    except Exception:
        pass


@receiver(user_logged_in)
def on_user_login(sender, request, user, **kwargs):
    try:
        action = 'login'
        if _recent_similar_exists(action, 'Auth', None, user):
            return
        UserAction.objects.create(user=user, action=action, target='Auth', description=f'Usuario {user.username} inició sesión')
    except Exception:
        pass


@receiver(user_logged_out)
def on_user_logout(sender, request, user, **kwargs):
    try:
        action = 'logout'
        if _recent_similar_exists(action, 'Auth', None, user):
            return
        UserAction.objects.create(user=user, action=action, target='Auth', description=f'Usuario {getattr(user, "username", "")} cerró sesión')
    except Exception:
        pass
