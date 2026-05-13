"""
Rôle de ce fichier:
- Point d'entrée WSGI (déploiement web classique).

Sans ce fichier:
- Déploiement WSGI impossible.
"""

import os

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pharmacie_stock.settings')

application = get_wsgi_application()
