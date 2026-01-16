import random

def afficher_regles():
    """Affiche les règles du jeu"""
    print("\n" + "="*50)
    print("RÈGLES DU JEU")
    print("="*50)
    print("Pierre bat Ciseaux")
    print("Ciseaux bat Papier")
    print("Papier bat Pierre")
    print("="*50 + "\n")

def obtenir_choix_joueur():
    """Demande et valide le choix du joueur"""
    choix_valides = ['pierre', 'papier', 'ciseaux']
    
    while True:
        choix = input("Choisissez (pierre/papier/ciseaux) ou 'q' pour quitter: ").lower()
        
        if choix == 'q':
            return None
        
        if choix in choix_valides:
            return choix
        
        print("❌ Choix invalide. Veuillez réessayer.")

def obtenir_choix_ordinateur():
    """Génère le choix aléatoire de l'ordinateur"""
    return random.choice(['pierre', 'papier', 'ciseaux'])

def determiner_gagnant(joueur, ordinateur):
    """Détermine le gagnant de la manche"""
    if joueur == ordinateur:
        return "égalité"
    
    regles = {
        'pierre': 'ciseaux',
        'ciseaux': 'papier',
        'papier': 'pierre'
    }
    
    if regles[joueur] == ordinateur:
        return "joueur"
    else:
        return "ordinateur"

def afficher_resultat(joueur, ordinateur, resultat):
    """Affiche le résultat de la manche"""
    emojis = {
        'pierre': '✊',
        'papier': '✋',
        'ciseaux': '✌️'
    }
    
    print(f"\nVous: {emojis[joueur]} {joueur.capitalize()}")
    print(f"Ordinateur: {emojis[ordinateur]} {ordinateur.capitalize()}")
    print("-" * 30)
    
    if resultat == "égalité":
        print("🤝 Égalité!")
    elif resultat == "joueur":
        print("🎉 Vous avez gagné!")
    else:
        print("💻 L'ordinateur a gagné!")

def jouer():
    """Fonction principale du jeu"""
    print("\n🎮 BIENVENUE AU JEU PIERRE-PAPIER-CISEAUX 🎮")
    afficher_regles()
    
    score_joueur = 0
    score_ordinateur = 0
    manches = 0
    
    while True:
        choix_joueur = obtenir_choix_joueur()
        
        if choix_joueur is None:
            break
        
        choix_ordinateur = obtenir_choix_ordinateur()
        resultat = determiner_gagnant(choix_joueur, choix_ordinateur)
        
        afficher_resultat(choix_joueur, choix_ordinateur, resultat)
        
        manches += 1
        if resultat == "joueur":
            score_joueur += 1
        elif resultat == "ordinateur":
            score_ordinateur += 1
        
        print(f"\n📊 Score - Vous: {score_joueur} | Ordinateur: {score_ordinateur} | Manches: {manches}")
        print()
    
    # Affichage du score final
    print("\n" + "="*50)
    print("PARTIE TERMINÉE")
    print("="*50)
    print(f"Score final - Vous: {score_joueur} | Ordinateur: {score_ordinateur}")
    
    if score_joueur > score_ordinateur:
        print("🏆 Félicitations! Vous avez gagné la partie!")
    elif score_ordinateur > score_joueur:
        print("😔 L'ordinateur a gagné la partie!")
    else:
        print("🤝 Match nul!")
    
    print("="*50)
    print("\nMerci d'avoir joué! 👋\n")

if __name__ == "__main__":
    jouer()
