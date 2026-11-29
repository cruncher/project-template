"""System checks for settings that must not survive into a deployment."""

from django.conf import settings
from django.core.checks import Error, register


@register()
def secret_key_is_overridden(app_configs, **kwargs):
    """Fail a non-DEBUG deployment that still signs with the placeholder key.

    ``settings/base.py`` ships a public placeholder so local development works
    without a secret. Password-reset tokens and session cookies are signed with
    this value, so a deployment running on it can be taken over by anyone who
    can read the repository. Every deployment overrides ``SECRET_KEY`` in the
    untracked ``settings/local.py``; this check makes a missing override fatal
    to ``manage.py check`` and ``migrate`` instead of silent.
    """
    if settings.DEBUG:
        return []
    placeholder = getattr(settings, "SECRET_KEY_PLACEHOLDER", None)
    if placeholder is None or settings.SECRET_KEY != placeholder:
        return []
    return [
        Error(
            "SECRET_KEY is still the development placeholder.",
            hint=(
                "Set SECRET_KEY to a long random value in "
                "settings/local.py. Reset passwords and re-login "
                "everyone if a deployment has been running on the placeholder."
            ),
            id="core.E001",
        )
    ]
