
from pathlib import Path
from datetime import timedelta
import os

from dotenv import load_dotenv

# ==================================
# BASE CONFIGURATION
# ==================================

BASE_DIR = Path(__file__).resolve().parent.parent
load_dotenv(dotenv_path=BASE_DIR / ".env")

SECRET_KEY = os.getenv(
    "SECRET_KEY",
    "django-insecure-change-this-in-production-123456789"
)

DEBUG = os.getenv("DEBUG", "False").lower() == "true"

ALLOWED_HOSTS = [
    host.strip()
    for host in os.getenv("ALLOWED_HOSTS", "*").split(",")
    if host.strip()
]

FRONTEND_BUILD_DIR = BASE_DIR.parent / "frontend" / "dist"

# ==================================
# FRONTEND URL
# ==================================

FRONTEND_URL = os.getenv(
    "FRONTEND_URL",
    "https://ai-seo-platform-frontend-7iasvgyg9-madhura24.vercel.app"
)

# ==================================
# EMAIL / BREVO CONFIGURATION
# ==================================

BREVO_API_KEY = os.getenv("BREVO_API_KEY")
DEFAULT_FROM_EMAIL = os.getenv("DEFAULT_FROM_EMAIL")
DOMAIN_NAME = os.getenv("DOMAIN_NAME", "SEO Ecosystem")

EMAIL_BACKEND = "django.core.mail.backends.smtp.EmailBackend"
EMAIL_HOST = "smtp-relay.brevo.com"
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.getenv("EMAIL_HOST_USER")
EMAIL_HOST_PASSWORD = os.getenv("EMAIL_HOST_PASSWORD")

# ==================================
# INSTALLED APPS
# ==================================

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",

    "corsheaders",
    "django_celery_results",
    "channels",
    "rest_framework",

    "accounts",
    "websites",
    "audits",
    "payments",
    "audit_results",
    "ai_recommendations",
    "process_status",
    "reports",
    "system",
    "ai_engine",
]

try:
    import django_filters
    INSTALLED_APPS.append("django_filters")
except ImportError:
    pass

# ==================================
# MIDDLEWARE
# ==================================

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "corsheaders.middleware.CorsMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

try:
    import whitenoise
    MIDDLEWARE.insert(
        1,
        "whitenoise.middleware.WhiteNoiseMiddleware"
    )
except ImportError:
    pass

# ==================================
# URL AND APPLICATION CONFIGURATION
# ==================================

ROOT_URLCONF = "config.urls"

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

# ==================================
# TEMPLATES
# ==================================

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [FRONTEND_BUILD_DIR],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.debug",
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

# ==================================
# DATABASE CONFIGURATION
# ==================================

try:
    import dj_database_url
except ImportError:
    dj_database_url = None

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://seo_user:seo_pass@localhost:5432/seo_db"
)

DB_NAME = os.getenv("DB_NAME", "seo_db")
DB_USER = os.getenv("DB_USER", "seo_user")
DB_PASSWORD = os.getenv("DB_PASSWORD", "seo_pass")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")

if DATABASE_URL and dj_database_url:
    DATABASES = {
        "default": dj_database_url.config(
            default=DATABASE_URL,
            conn_max_age=600,
            ssl_require=False,
        )
    }
else:
    DATABASES = {
        "default": {
            "ENGINE": "django.db.backends.postgresql",
            "NAME": DB_NAME,
            "USER": DB_USER,
            "PASSWORD": DB_PASSWORD,
            "HOST": DB_HOST,
            "PORT": DB_PORT,
            "CONN_MAX_AGE": 600,
        }
    }

AUTH_USER_MODEL = "accounts.User"

# ==================================
# REST FRAMEWORK + JWT
# ==================================

REST_FRAMEWORK = {
    "DEFAULT_AUTHENTICATION_CLASSES": (
        "rest_framework_simplejwt.authentication.JWTAuthentication",
    )
}

SIMPLE_JWT = {
    "ACCESS_TOKEN_LIFETIME": timedelta(hours=24),
    "REFRESH_TOKEN_LIFETIME": timedelta(days=7),
}

# ==================================
# REDIS + CELERY
# ==================================

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://127.0.0.1:6379/0"
)

CELERY_BROKER_URL = REDIS_URL
CELERY_RESULT_BACKEND = "django-db"

CELERY_ACCEPT_CONTENT = ["json"]
CELERY_TASK_SERIALIZER = "json"
CELERY_RESULT_SERIALIZER = "json"
CELERY_TIMEZONE = "UTC"

# ==================================
# DJANGO CHANNELS
# ==================================

CHANNEL_LAYERS = {
    "default": {
        "BACKEND": "channels_redis.core.RedisChannelLayer",
        "CONFIG": {
            "hosts": [REDIS_URL],
        },
    },
}

# ==================================
# CORS CONFIGURATION
# ==================================

CORS_ALLOWED_ORIGINS = [
    "https://ai-seo-platform-frontend-ivory.vercel.app",
    "https://ai-seo-platform-frontend-7iasvgyg9-madhura24.vercel.app",
]

if FRONTEND_URL and FRONTEND_URL not in CORS_ALLOWED_ORIGINS:
    CORS_ALLOWED_ORIGINS.append(FRONTEND_URL)

CORS_EXPOSE_HEADERS = [
    "Content-Disposition",
]

# ==================================
# CSRF CONFIGURATION
# ==================================

CSRF_TRUSTED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    "https://ai-seo-platform-frontend-ivory.vercel.app",
    "https://ai-seo-platform-frontend-7iasvgyg9-madhura24.vercel.app",
]

if FRONTEND_URL and FRONTEND_URL not in CSRF_TRUSTED_ORIGINS:
    CSRF_TRUSTED_ORIGINS.append(FRONTEND_URL)

# ==================================
# STATIC FILES + WHITENOISE
# ==================================

STATIC_URL = "static/"
STATICFILES_DIRS = []
STATIC_ROOT = BASE_DIR / "staticfiles"

try:
    import whitenoise
    STATICFILES_STORAGE = (
        "whitenoise.storage.CompressedManifestStaticFilesStorage"
    )
except ImportError:
    pass

# ==================================
# GENERAL SETTINGS
# ==================================

TIME_ZONE = "UTC"
USE_TZ = True

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ==================================
# RAZORPAY CONFIGURATION
# ==================================

RAZORPAY_KEY_ID = os.getenv("RAZORPAY_KEY_ID", "")
RAZORPAY_KEY_SECRET = os.getenv("RAZORPAY_KEY_SECRET", "")

# ==================================
# GROQ AI ENGINE
# ==================================

GROQ_API_KEY = os.getenv("GROQ_API_KEY", "")
GROQ_MODEL = os.getenv(
    "GROQ_MODEL",
    "openai/gpt-oss-20b"
)

RUN_LEGACY_AUDIT_AI = False
