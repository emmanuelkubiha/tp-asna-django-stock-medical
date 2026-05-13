-- Rôle de ce fichier:
-- Script SQL minimal du TP (version simple):
-- 1) une table utilisateur (login + mot de passe)
-- 2) une table produit
-- 3) une table mouvement de stock
--
-- Sans ce fichier:
-- Impossible d'initialiser rapidement la base MySQL du TP.
--
-- Important:
-- Ce script crée uniquement les tables métier du TP.
-- Les tables Django (auth_user, django_session, etc.) viennent des migrations Django.
--
-- Tables Django (auth_*, django_*) : FACULTATIF pour ce TP simple.
-- Pourquoi les utiliser si besoin:
-- 1) sécurité prête à l'emploi (authentification robuste)
-- 2) gestion des rôles et permissions (groupes)
-- 3) interface /admin/ directement exploitable
--
-- Où les activer si tu veux les avoir:
-- A) dans pharmacie_stock/settings.py -> INSTALLED_APPS inclure:
--    django.contrib.auth, django.contrib.contenttypes,
--    django.contrib.sessions, django.contrib.admin
-- B) dans pharmacie_stock/urls.py -> path('admin/', admin.site.urls)
-- C) exécuter: python manage.py migrate
-- D) créer admin: python manage.py createsuperuser
--
-- Si tu ne veux PAS ces tables:
-- - garder ce script simple (utilisateur, produit, mouvement_stock)
-- - gérer login/logout toi-même dans le code.

CREATE DATABASE IF NOT EXISTS stock_pharmacie_hopital
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

USE stock_pharmacie_hopital;

SET FOREIGN_KEY_CHECKS = 0;
DROP TABLE IF EXISTS mouvement_stock;
DROP TABLE IF EXISTS produit;
DROP TABLE IF EXISTS utilisateur;
DROP TABLE IF EXISTS categorie;
DROP TABLE IF EXISTS fournisseur;
SET FOREIGN_KEY_CHECKS = 1;

-- Table utilisateur simple (connexion / déconnexion)
CREATE TABLE utilisateur (
  id INT AUTO_INCREMENT PRIMARY KEY,
  login VARCHAR(100) NOT NULL UNIQUE,
  mot_de_passe VARCHAR(255) NOT NULL,
  actif TINYINT(1) NOT NULL DEFAULT 1,
  date_creation DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP
);

-- Table produit
CREATE TABLE produit (
  id INT AUTO_INCREMENT PRIMARY KEY,
  nom VARCHAR(150) NOT NULL,
  quantite_stock INT NOT NULL DEFAULT 0,
  seuil_alerte INT NOT NULL DEFAULT 5,
  date_peremption DATE NULL
);

-- Table des mouvements (entrée/sortie)
CREATE TABLE mouvement_stock (
  id INT AUTO_INCREMENT PRIMARY KEY,
  produit_id INT NOT NULL,
  type_mouvement ENUM('entree','sortie') NOT NULL,
  quantite INT NOT NULL,
  date_mouvement DATETIME NOT NULL DEFAULT CURRENT_TIMESTAMP,
  FOREIGN KEY (produit_id) REFERENCES produit(id) ON DELETE CASCADE
);

-- Exemple utilisateur de test (mot de passe hashé en SHA-256)
-- NOTE: pour un vrai projet, préférer bcrypt/argon2 côté application.
INSERT INTO utilisateur (login, mot_de_passe)
VALUES ('admin', SHA2('admin123', 256));

-- Superadmin Django (admin /admin/) n'est pas créé par ce SQL.
-- Pour le créer: python manage.py createsuperuser
