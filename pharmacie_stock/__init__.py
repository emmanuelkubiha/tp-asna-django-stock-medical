"""
Rôle de ce fichier:
- Initialise PyMySQL pour que Django parle à MySQL.

Sans ce fichier:
- Risque d'erreur de driver MySQLdb au démarrage.
"""

import pymysql

pymysql.install_as_MySQLdb()
