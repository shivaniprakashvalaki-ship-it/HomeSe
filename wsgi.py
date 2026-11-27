import os
import sys
from pathlib import Path

from django.core.exceptions import ImproperlyConfigured
from django.core.wsgi import get_wsgi_application

sys.path.insert(0, str(Path(__file__).resolve().parent))
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "settings")
application = get_wsgi_application()

# Fail loudly at runtime (visible in Vercel > Logs) instead of breaking the build.
from django.conf import settings  # noqa: E402

if settings.CONFIG_ERRORS:
    raise ImproperlyConfigured(" | ".join(settings.CONFIG_ERRORS))
