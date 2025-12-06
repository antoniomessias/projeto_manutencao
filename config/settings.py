from pathlib import Path

BASE_DIR=Path(__file__).resolve().parent.parent

SECRET_KEY='demo'

DEBUG=True

ALLOWED_HOSTS=[]

INSTALLED_APPS=['django.contrib.admin','django.contrib.auth','django.contrib.contenttypes',
'django.contrib.sessions','django.contrib.messages','django.contrib.staticfiles',
'crispy_forms','crispy_bootstrap5','core']

CRISPY_ALLOWED_TEMPLATE_PACKS="bootstrap5"

CRISPY_TEMPLATE_PACK="bootstrap5"

MIDDLEWARE=['django.middleware.security.SecurityMiddleware','django.contrib.sessions.middleware.SessionMiddleware',
'django.middleware.common.CommonMiddleware','django.middleware.csrf.CsrfViewMiddleware',
'django.contrib.auth.middleware.AuthenticationMiddleware','django.contrib.messages.middleware.MessageMiddleware']

ROOT_URLCONF='config.urls'

TEMPLATES = [{
    'BACKEND': 'django.template.backends.django.DjangoTemplates',
    'DIRS': [BASE_DIR / 'templates'],
    'APP_DIRS': True,
    'OPTIONS': {
        'context_processors': [
            'django.template.context_processors.debug',
            'django.template.context_processors.request',
            'django.contrib.auth.context_processors.auth',
            'django.contrib.messages.context_processors.messages',
        ],
    },
}]

WSGI_APPLICATION='config.wsgi.application'

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': 'neondb',
        'USER': 'neondb_owner',
        'PASSWORD': 'npg_h1TtCMq7zmQw',
        'HOST': 'ep-square-shadow-ahspdayx-pooler.c-3.us-east-1.aws.neon.tech',
        'PORT': '5432',
        'OPTIONS': {
            'sslmode': 'require',
        }
    }
}

STATIC_URL='static/'

STATICFILES_DIRS=[BASE_DIR/'static']

LOGIN_URL='/login/'

LOGIN_REDIRECT_URL='/'

LOGOUT_REDIRECT_URL='/login/'

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

