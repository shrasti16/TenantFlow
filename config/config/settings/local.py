from .base import *

DEBUG = True

ALLOWED_HOSTS = ["*"]

# Development-only apps
INSTALLED_APPS += [

]

# Development-only middleware
MIDDLEWARE += [

]

# Local email backend
EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"