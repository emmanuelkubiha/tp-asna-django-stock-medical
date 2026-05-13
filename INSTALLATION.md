# INSTALLATION - NOUVELLE MACHINE (macOS ET WINDOWS)

## 1) Prérequis communs (début)
- Installer Python 3.10+
- Avoir MySQL démarré (MAMP, XAMPP, MySQL local)
- Ouvrir un terminal dans le dossier du projet

Dépendances Python à installer:
- django
- pymysql
- python-decouple

---

## 2) macOS (zsh)

```bash
# Aller dans le projet
cd /Applications/MAMP/htdocs/My-Django-Projets/tp-stock-medical

# Créer et activer l'environnement virtuel
python3 -m venv .venv
source .venv/bin/activate

# Installer les dépendances
pip install --upgrade pip
pip install django pymysql python-decouple

# Créer/mettre à jour la base TP (MAMP MySQL doit être démarré)
/Applications/MAMP/Library/bin/mysql80/bin/mysql -h127.0.0.1 -P8889 -uroot -proot < database/create_db_stock_tp.sql

# Lancer Django
python manage.py runserver 8000
```

---

## 3) Windows (PowerShell)

```powershell
# Aller dans le projet (adapter le chemin)
cd C:\chemin\vers\tp-stock-medical

# Créer et activer l'environnement virtuel
python -m venv .venv
.venv\Scripts\Activate.ps1

# Installer les dépendances
pip install --upgrade pip
pip install django pymysql python-decouple

# Importer le script SQL (adapter le chemin vers mysql.exe)
C:\xampp\mysql\bin\mysql.exe -h127.0.0.1 -P3306 -uroot -p < database\create_db_stock_tp.sql

# Lancer Django
python manage.py runserver 8000
```

## 4) Windows (CMD)

```bat
cd C:\chemin\vers\tp-stock-medical
python -m venv .venv
.venv\Scripts\activate.bat
pip install --upgrade pip
pip install django pymysql python-decouple
python manage.py runserver 8000
```

---

## 5) Activer / désactiver l'environnement virtuel

macOS (zsh):
```bash
source .venv/bin/activate
deactivate
```

Windows PowerShell:
```powershell
.venv\Scripts\Activate.ps1
deactivate
```

Windows CMD:
```bat
.venv\Scripts\activate.bat
deactivate
```

---

## 6) URLs du projet
- Application: http://127.0.0.1:8000/
- Connexion: http://127.0.0.1:8000/connexion/
- Admin Django: http://127.0.0.1:8000/admin/

## 7) Compte admin Django (créé pour le TP)
- username: admin
- email: admin@tp.local
- mot de passe: admin12345

Important:
- Change le mot de passe après la première connexion.

Si le compte n'existe pas sur une autre machine, exécuter:

```bash
source .venv/bin/activate
python manage.py shell -c "from django.contrib.auth import get_user_model; User=get_user_model(); u,created=User.objects.get_or_create(username='admin', defaults={'email':'admin@tp.local'}); u.email='admin@tp.local'; u.is_staff=True; u.is_superuser=True; u.is_active=True; u.set_password('admin12345'); u.save(); print('CREATED' if created else 'UPDATED')"
```
