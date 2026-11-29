from django.apps import AppConfig


class CruncherConfig(AppConfig):
    name = "apps.cruncher"

    def ready(self):
        from . import checks  # noqa: F401
