from django.apps import AppConfig


class DrfAppConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'drf_app'
    def ready(self):
        import drf_app.signals
