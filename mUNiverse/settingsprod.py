from pathlib import Path
import os
from dotenv import load_dotenv

load_dotenv()

                                                                
BASE_DIR = Path(__file__).resolve().parent.parent


                                                              
                                                                       

                                                                  
SECRET_KEY = os.environ.get("SECRET_KEY", "")

                                                                 
DEBUG = False

                
                                  
ALLOWED_HOSTS = ['muniverse.tech', 'www.muniverse.tech', '.muniverse.tech']

                                                                  
CSRF_TRUSTED_ORIGINS = [
    'https://muniverse.tech',
    'https://www.muniverse.tech',
    'https://*.muniverse.tech',
]



DAISY_SETTINGS = {
    "SITE_LOGO": "/media/mUNiverseLogo.svg",
                                
}

                        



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
    'anymail',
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
        'ENGINE': 'django.db.backends.postgresql_psycopg2',
        'NAME': 'muniverse',
        'USER': 'muniverseadmin',
        'PASSWORD': os.environ.get("DB_PASSWORD", ""),
        'HOST': '127.0.0.1',
        'PORT': '5432',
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


                                        
                                                           

STATIC_URL = 'static/'
MEDIA_URL = 'media/'

STATIC_ROOT = BASE_DIR / 'assets'
MEDIA_ROOT = BASE_DIR / 'media'

STATICFILES_DIRS = [BASE_DIR / 'static']

                                
                                                                        

DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

                 
UPLOAD_MALWARE_SCAN_ENABLED = _env_bool('UPLOAD_MALWARE_SCAN_ENABLED', False)
UPLOAD_MALWARE_SCAN_STRICT = _env_bool('UPLOAD_MALWARE_SCAN_STRICT', True)
UPLOAD_MALWARE_SCANNER_COMMAND = os.environ.get(
    'UPLOAD_MALWARE_SCANNER_COMMAND',
    'clamscan --no-summary --infected',
)

                          
LOGIN_URL = '/users/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'

                                                                            
                                                                               
                                                                            
                                                                        
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

SECURE_SSL_REDIRECT = False

                                        
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True

                                                                        
CSRF_COOKIE_SAMESITE = 'Lax'
SESSION_COOKIE_SAMESITE = 'Lax'

                                                        
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_PROXY_SSL_HEADER = ('HTTP_X_FORWARDED_PROTO', 'https')

                                                                              
                     
                                                                              
                                               
                                                                  

                                         
                                                                    


                                                               
                                                               
                  
                      
                                                                              
                                      
                                                                     

                                                              
                                                              
                              
                 
                     
                                             
                                            
                                                                  

                                                            
                                                              
                                 
                 
                     
                                                      
                                              
                                                               

                               
                                                              
                                
                 
                     
                                                               
                                              
                                                                                


EMAIL_BACKEND = 'anymail.backends.brevo.EmailBackend'
ANYMAIL = {
    'BREVO_API_KEY': os.environ.get("BREVO_API_KEY", ""),
}
DEFAULT_FROM_EMAIL = 'mUNiverse <no-reply@muniverse.tech>'
                                                  
SITE_URL = 'https://muniverse.tech'

                             
                             
                                                            
                                
