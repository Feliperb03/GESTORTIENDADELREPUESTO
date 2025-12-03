from django.apps import AppConfig


class GestorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'gestor'
    def ready(self):
        # Import signals to register handlers
        try:
            from . import signals  # noqa: F401
        except Exception:
            pass
