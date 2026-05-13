"""
Rôle de ce fichier:
- Définit les formulaires HTML du projet (connexion, ajout produit, mouvement).

Sans ce fichier:
- Il faut coder les champs HTML manuellement dans chaque template.
"""

import hashlib

from django import forms

from .models import Produit, MouvementStock


# -----------------------------------------------
# Formulaire de connexion utilisateur
# Utilise notre table `utilisateur` (pas Django auth).
# -----------------------------------------------
class ConnexionForm(forms.Form):
    login = forms.CharField(
        label='Login',
        max_length=100,
        widget=forms.TextInput(attrs={'placeholder': 'Votre login', 'class': 'form-control border-start-0 ps-0'})
    )
    mot_de_passe = forms.CharField(
        label='Mot de passe',
        widget=forms.PasswordInput(attrs={'placeholder': '••••••••', 'class': 'form-control border-start-0 ps-0'})
    )

    def hash_mdp(self, mdp_clair):
        """Transforme le mot de passe en hash SHA-256 (même méthode que le SQL)."""
        return hashlib.sha256(mdp_clair.encode()).hexdigest()


# -----------------------------------------------
# Formulaire d'ajout de produit
# -----------------------------------------------
class ProduitForm(forms.ModelForm):
    class Meta:
        model = Produit
        fields = ['nom', 'quantite_stock', 'seuil_alerte', 'date_peremption']
        labels = {
            'nom': 'Nom du produit',
            'quantite_stock': 'Quantité en stock',
            'seuil_alerte': "Seuil d'alerte (alerte si stock <= seuil)",
            'date_peremption': 'Date de péremption (optionnel)',
        }
        widgets = {
            'nom':            forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Ex: Paracétamol 500mg'}),
            'quantite_stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'seuil_alerte':   forms.NumberInput(attrs={'class': 'form-control'}),
            'date_peremption':forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
        }


class MouvementForm(forms.ModelForm):
    class Meta:
        model = MouvementStock
        fields = ['produit', 'type_mouvement', 'quantite']
        widgets = {
            'produit':        forms.Select(attrs={'class': 'form-select'}),
            'type_mouvement': forms.Select(attrs={'class': 'form-select'}),
            'quantite':       forms.NumberInput(attrs={'class': 'form-control'}),
        }
        labels = {
            'produit': 'Produit',
            'type_mouvement': "Type d'opération",
            'quantite': 'Quantité',
        }
