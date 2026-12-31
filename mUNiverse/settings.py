from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

BASE_DIR = Path(__file__).resolve().parent.parent


SECRET_KEY = os.environ.get('SECRET_KEY', 'django-insecure-local-development-only')

DEBUG = True

ALLOWED_HOSTS = ['*']



DAISY_SETTINGS = {
    "SITE_LOGO": "/media/mUNiverseLogo.svg",
}

CSRF_FAILURE_VIEW = 'mUNiverse.views.csrf_failure'

INSTALLED_APPS = [
    'django_daisy',
    'django.contrib.humanize',
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'users',
    'roll_call',
    'django.contrib.sitemaps'
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'mUNiverse.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'mUNiverse.wsgi.application'


          
                                                               

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',
        'NAME': BASE_DIR / 'db.sqlite3',
    }
}


                     
                                                                              

AUTH_PASSWORD_VALIDATORS = [
    {
        'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator',
    },
    {
        'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator',
    },
]


                      
                                                    

LANGUAGE_CODE = 'en-us'

                                                                               
                                                                              
USE_TZ = True
try:
                                                                              
                                                                              
                                                                       
    from tzlocal import get_localzone_name                

    TIME_ZONE = get_localzone_name()
except Exception:
                                                                          
    TIME_ZONE = 'Africa/Cairo'

USE_I18N = True


                                        
                                                           

STATIC_URL = '/static/'
MEDIA_URL = 'media/'

STATIC_ROOT = BASE_DIR / 'assets'
MEDIA_ROOT = BASE_DIR / 'media'

STATICFILES_DIRS = [BASE_DIR / 'static']

                                
                                                                        

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

                 
UPLOAD_MALWARE_SCAN_ENABLED = os.environ.get('UPLOAD_MALWARE_SCAN_ENABLED', '0').lower() in ('1', 'true', 'yes')
UPLOAD_MALWARE_SCAN_STRICT = os.environ.get('UPLOAD_MALWARE_SCAN_STRICT', '0').lower() in ('1', 'true', 'yes')
UPLOAD_MALWARE_SCANNER_COMMAND = os.environ.get(
    'UPLOAD_MALWARE_SCANNER_COMMAND',
    'clamscan --no-summary --infected',
)

                          
LOGIN_URL = '/users/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

                                                                              
                     
                                                                              
                                               
                                                                  

                                         
                                                                    


                                                               
                                                               
                  
                      
                                                                              
                                      
                                                                     

                                                              
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', '')
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', '')
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', 'mUNiverse Staff <noreply@example.com>')

                                                            
                                                               
                                  
                  
                      
                                                       
                                               
                                                                

                               
                                                               
                                 
                  
                      
                                                                
                                               
                                                                                 


                                                  
SITE_URL = 'http://localhost:6796'

                             
                             
                                                            
                                
