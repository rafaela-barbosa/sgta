"""
ASGI config for config project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.0/howto/deployment/asgi/
"""

<<<<<<< HEAD
#   criado para suportar aplicações assíncronas, como aplicações em tempo real.

=======
>>>>>>> 3aa3dbd15f97354ef99d83ebecbf7f922f10bd65
import os

from django.core.asgi import get_asgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_asgi_application()
