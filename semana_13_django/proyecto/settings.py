from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# Configuración para el servidor local de la clase.
SECRET_KEY = "django-insecure-ejemplo-local-programacion-1"
DEBUG = True
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]
LANGUAGE_CODE = "es"

ROOT_URLCONF = "proyecto.urls"
INSTALLED_APPS = []
MIDDLEWARE = []
DATABASES = {}

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [BASE_DIR / "plantillas"],
    }
]
