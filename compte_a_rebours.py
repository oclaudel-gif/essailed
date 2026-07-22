#!/usr/bin/env python3
"""
Compte à rebours jusqu'au 24 juin 2028 à 14h00 avec affichage digital 7-segment.

Ce module peut être utilisé de deux manières :
1. En ligne de commande : `python3 compte_a_rebours.py`
2. Comme module : `from compte_a_rebours import calculer_temps_restant, formater_temps_restant`
"""

from datetime import datetime, timedelta
import time
import sys
import os

# Date cible : 24 juin 2028 à 14h00
DATE_CIBLE = datetime(2028, 6, 24, 14, 0, 0)


def calculer_temps_restant(date_cible: datetime = DATE_CIBLE) -> timedelta:
    """
    Calcule le temps restant jusqu'à la date cible.
    
    Args:
        date_cible: La date et heure cible (par défaut : 24 juin 2028 à 14h00).
    
    Returns:
        timedelta: Le temps restant.
    """
    maintenant = datetime.now()
    return date_cible - maintenant


def formater_temps_restant(delta: timedelta) -> dict:
    """
    Formate le temps restant en jours, heures, minutes, secondes.
    
    Args:
        delta: Le temps restant (timedelta).
    
    Returns:
        dict: Dictionnaire avec les valeurs formatées.
    """
    jours = delta.days
    secondes = delta.seconds
    heures = secondes // 3600
    minutes = (secondes % 3600) // 60
    secondes = secondes % 60
    
    return {
        'jours': jours,
        'heures': heures,
        'minutes': minutes,
        'secondes': secondes
    }


# Définition des chiffres en style 7-segment ASCII
SEGMENT_DIGITS = {
    '0': [" ████ ", "█    █", "█    █", "█    █", " ████ "],
    '1': ["   █  ", "  ██  ", "   █  ", "   █  ", " █████"],
    '2': [" ████ ", "█    █", "    █ ", "   █  ", "█████"],
    '3': ["████  ", "    █ ", " ███  ", "    █ ", "████  "],
    '4': ["█   █ ", "█   █ ", "█████ ", "    █ ", "    █ "],
    '5': ["█████", "█     ", "████  ", "    █ ", "████  "],
    '6': [" ████ ", "█     ", "████  ", "█    █", " ████ "],
    '7': ["█████", "    █ ", "   █  ", "  █   ", " █    "],
    '8': [" ████ ", "█    █", " ████ ", "█    █", " ████ "],
    '9': [" ████ ", "█    █", " █████", "    █ ", " ████ "],
    ' ': ["      ", "      ", "      ", "      ", "      "],
    '-': ["      ", "  ███  ", "      ", "  ███  ", "      "],
    ':': ["  ██  ", "  ██  ", "      ", "  ██  ", "  ██  "],
}


def afficher_chiffre_7segment(chiffre: str, height: int = 5) -> list:
    """
    Retourne l'affichage 7-segment d'un chiffre.
    
    Args:
        chiffre: Le chiffre ou caractère à afficher.
        height: Hauteur de l'affichage (par défaut: 5 lignes).
    
    Returns:
        list: Liste des lignes pour afficher le chiffre.
    """
    return SEGMENT_DIGITS.get(chiffre, SEGMENT_DIGITS[' '])


def afficher_compte_a_rebours_ascii(date_cible: datetime = DATE_CIBLE, intervalle: float = 1.0) -> None:
    """
    Affiche le compte à rebours en style 7-segment ASCII dans la console.
    
    Args:
        date_cible: La date et heure cible (par défaut : 24 juin 2028 à 14h00).
        intervalle: Intervalle de rafraîchissement en secondes (par défaut: 1 seconde).
    """
    print(f"\n{'=' * 60}")
    print(f"  COMPTE À REBOURS - {date_cible.strftime('%d %B %Y à %H:%M:%S')}")
    print(f"{'=' * 60}\n")
    print("Appuyez sur Ctrl+C pour arrêter.\n")
    
    try:
        while True:
            temps_restant = calculer_temps_restant(date_cible)
            
            if temps_restant.total_seconds() <= 0:
                # Afficher un message de fin
                fin_message = [
                    " ███████████████████████████████████ ",
                    "█  ⏰  C'EST  L'HEURE  !  ⏰    █",
                    "█                                   █",
                    " ██████████████████████████████████ ",
                    "                                   "
                ]
                for line in fin_message:
                    print(line)
                print("\nLe compte à rebours est terminé !")
                break
            
            # Formater le temps
            temps = formater_temps_restant(temps_restant)
            
            # Créer les lignes pour l'affichage
            jours_str = f"{temps['jours']:03d}"
            heures_str = f"{temps['heures']:02d}"
            minutes_str = f"{temps['minutes']:02d}"
            secondes_str = f"{temps['secondes']:02d}"
            
            # Structure: JJJ HH:MM:SS
            display_text = f"{jours_str} {heures_str} {minutes_str} {secondes_str}"
            
            # Afficher chaque ligne du 7-segment
            os.system('cls' if os.name == 'nt' else 'clear')
            
            print(f"\n{'=' * 60}")
            print(f"  COMPTE À REBOURS - {date_cible.strftime('%d %B %Y à %H:%M:%S')}")
            print(f"{'=' * 60}\n")
            
            # Afficher les 5 lignes du 7-segment
            for i in range(5):
                line = "  "
                for char in display_text:
                    line += afficher_chiffre_7segment(char)[i] + " "
                print(line)
            
            print(f"\n{'=' * 60}")
            print(f"  Jours: {temps['jours']} | Heures: {temps['heures']:02d} | Minutes: {temps['minutes']:02d} | Secondes: {temps['secondes']:02d}")
            print(f"{'=' * 60}\n")
            print("Appuyez sur Ctrl+C pour arrêter.")
            
            time.sleep(intervalle)
    except KeyboardInterrupt:
        print("\nCompte à rebours arrêté par l'utilisateur.")


def afficher_compte_a_rebours(date_cible: datetime = DATE_CIBLE, intervalle: float = 1.0) -> None:
    """
    Affiche le compte à rebours en temps réel dans la console (version simple).
    
    Args:
        date_cible: La date et heure cible (par défaut : 24 juin 2028 à 14h00).
        intervalle: Intervalle de rafraîchissement en secondes (par défaut: 1 seconde).
    """
    print(f"Compte à rebours jusqu'au {date_cible.strftime('%d %B %Y à %H:%M:%S')}")
    print("Appuyez sur Ctrl+C pour arrêter.\n")
    
    try:
        while True:
            temps_restant = calculer_temps_restant(date_cible)
            
            if temps_restant.total_seconds() <= 0:
                print("⏰ C'est l'heure ! Le compte à rebours est terminé.")
                break
            
            temps = formater_temps_restant(temps_restant)
            sys.stdout.write(f"\rTemps restant: {temps['jours']} jours, {temps['heures']:02d}h {temps['minutes']:02d}m {temps['secondes']:02d}s")
            sys.stdout.flush()
            
            time.sleep(intervalle)
    except KeyboardInterrupt:
        print("\nCompte à rebours arrêté par l'utilisateur.")


if __name__ == "__main__":
    # Vérifier si l'utilisateur veut l'affichage ASCII
    ascii_mode = False
    if len(sys.argv) > 1 and sys.argv[1] == '--ascii':
        ascii_mode = True
    
    if ascii_mode:
        afficher_compte_a_rebours_ascii()
    else:
        afficher_compte_a_rebours()
