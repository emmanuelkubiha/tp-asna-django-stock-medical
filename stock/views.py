"""
Rôle de ce fichier:
- Contient toute la logique des pages:
  connexion, déconnexion, tableau de bord, produits, mouvements de stock.

Sans ce fichier:
- Les URLs n'affichent aucune page dynamique.
"""

import hashlib

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

from .models import Utilisateur, Produit, MouvementStock
from .forms import ConnexionForm, ProduitForm, MouvementForm


# -----------------------------------------------
# Utilitaire: vérifie si l'utilisateur est connecté
# (on stocke son login en session)
# -----------------------------------------------
def est_connecte(request):
    return request.session.get('utilisateur_login') is not None


def connexion_requise(view_func):
    """Décorateur maison: redirige vers connexion si pas de session."""
    def wrapper(request, *args, **kwargs):
        if not est_connecte(request):
            messages.error(request, 'Vous devez vous connecter.')
            return redirect('connexion')
        return view_func(request, *args, **kwargs)
    wrapper.__name__ = view_func.__name__
    return wrapper


# -----------------------------------------------
# Page connexion
# Compare login + hash SHA-256 avec la table `utilisateur`
# -----------------------------------------------
def connexion(request):
    if est_connecte(request):
        return redirect('tableau_bord')

    form = ConnexionForm(request.POST or None)

    if request.method == 'POST' and form.is_valid():
        login = form.cleaned_data['login']
        mdp_hash = hashlib.sha256(
            form.cleaned_data['mot_de_passe'].encode()
        ).hexdigest()

        try:
            utilisateur = Utilisateur.objects.get(
                login=login, mot_de_passe=mdp_hash, actif=True
            )
            # Enregistre la session utilisateur
            request.session['utilisateur_login'] = utilisateur.login
            request.session['utilisateur_id'] = utilisateur.id
            messages.success(request, f'Bienvenue {utilisateur.login} !')
            return redirect('tableau_bord')
        except Utilisateur.DoesNotExist:
            messages.error(request, 'Login ou mot de passe incorrect.')

    return render(request, 'stock/connexion.html', {'form': form})


# -----------------------------------------------
# Déconnexion: supprime la session
# -----------------------------------------------
def deconnexion(request):
    request.session.flush()
    messages.success(request, 'Vous avez bien été déconnecté.')
    return redirect('connexion')


# -----------------------------------------------
# Tableau de bord
# Affiche résumé du stock + alertes + derniers mouvements
# -----------------------------------------------
@connexion_requise
def tableau_bord(request):
    produits = Produit.objects.all()
    # Produits dont le stock est inférieur ou égal au seuil d'alerte
    alertes = [p for p in produits if p.quantite_stock <= p.seuil_alerte]
    derniers_mouvements = MouvementStock.objects.select_related('produit').order_by('-date_mouvement')[:10]

    context = {
        'total_produits': produits.count(),
        'nb_alertes': len(alertes),
        'alertes': alertes,
        'derniers_mouvements': derniers_mouvements,
    }
    return render(request, 'stock/tableau_bord.html', context)


# Fonction orpheline supprimée (elle causait l'erreur ci-dessus)


# -----------------------------------------------
# Liste des produits
# -----------------------------------------------
@connexion_requise
def liste_produits(request):
    produits = Produit.objects.all().order_by('nom')
    return render(request, 'stock/produits/liste.html', {'produits': produits})


@connexion_requise
def modifier_produit(request, pk):
    """Modifier un produit existant (pré-remplit le formulaire avec les données actuelles)."""
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        form = ProduitForm(request.POST, instance=produit)
        if form.is_valid():
            form.save()
            messages.success(request, f'Produit « {produit.nom} » mis à jour avec succès.')
            return redirect('liste_produits')
    else:
        form = ProduitForm(instance=produit)
    return render(request, 'stock/produits/modifier.html', {'form': form, 'produit': produit})


# -----------------------------------------------
# Ajout d'un produit
# -----------------------------------------------
@connexion_requise
def ajouter_produit(request):
    form = ProduitForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Produit ajouté avec succès.')
        return redirect('liste_produits')
    return render(request, 'stock/produits/ajout.html', {'form': form})


# -----------------------------------------------
# Suppression d'un produit
# -----------------------------------------------
@connexion_requise
def supprimer_produit(request, pk):
    produit = get_object_or_404(Produit, pk=pk)
    if request.method == 'POST':
        produit.delete()
        messages.success(request, 'Produit supprimé.')
        return redirect('liste_produits')
    return render(request, 'stock/produits/confirmer_suppression.html', {'produit': produit})


# -----------------------------------------------
# Ajout d'un mouvement de stock (entrée ou sortie)
# Met à jour automatiquement quantite_stock du produit
# -----------------------------------------------
@connexion_requise
def ajouter_mouvement(request):
    form = MouvementForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        mouvement = form.save(commit=False)
        produit = mouvement.produit

        if mouvement.type_mouvement == MouvementStock.SORTIE:
            if produit.quantite_stock < mouvement.quantite:
                messages.error(request, f'Stock insuffisant. Disponible: {produit.quantite_stock}')
                return render(request, 'stock/mouvements/ajout.html', {'form': form})
            produit.quantite_stock -= mouvement.quantite
        else:
            produit.quantite_stock += mouvement.quantite

        produit.save()
        mouvement.save()
        messages.success(request, f'Mouvement enregistré. Nouveau stock: {produit.quantite_stock}')
        return redirect('liste_mouvements')

    return render(request, 'stock/mouvements/ajout.html', {'form': form})


# -----------------------------------------------
# Liste des mouvements de stock
# -----------------------------------------------
@connexion_requise
def liste_mouvements(request):
    mouvements = MouvementStock.objects.select_related('produit').order_by('-date_mouvement')
    return render(request, 'stock/mouvements/liste.html', {'mouvements': mouvements})
