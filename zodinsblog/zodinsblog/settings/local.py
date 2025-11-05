import os

from zodinsblog.settings.base import *


DEBUG = True
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
STATIC_ROOT = BASE_DIR / 'static'

SECRET_KEY = 'thissecretkeyisabsolutelynotSECURE666420'
