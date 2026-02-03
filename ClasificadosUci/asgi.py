"""
ASGI config for ClasificadosUci project.

It exposes the ASGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/4.2/howto/deployment/asgi/
"""

import os

from django.core.asgi import get_asgi_application

import utils.transport
import utils.session
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ClasificadosUci.settings')

application = get_asgi_application()
