"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/wsgi/
"""

<<<<<<< HEAD
#   É um padrão que define como servidores web conversam com aplicações Python.

=======
>>>>>>> 3aa3dbd15f97354ef99d83ebecbf7f922f10bd65
import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
