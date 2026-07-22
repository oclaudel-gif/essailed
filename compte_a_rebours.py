#!/usr/bin/env python3
"""
Compte à rebours jusqu'au 24 juin 2028 à 14h00.

Ce module peut être utilisé de deux manières :
1. En ligne de commande : `python3 compte_a_rebours.py`
2. Comme module : `from compte_a_rebours import calculer_temps_restant, formater_temps_restant`
"""

from datetime import datetime, timedelta
import time
import sys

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


def formater_temps_restant(delta: timedelta) -> str:
    """
    Formate le temps restant en jours, heures, minutes, secondes.
    
    Args:
        delta: Le temps restant (timedelta).
    
    Returns:
        str: Le temps formaté (ex: "703 jours, 04h 39m 23s").
    """
    jours = delta.days
    secondes = delta.seconds
    heures = secondes // 3600
    minutes = (secondes % 3600) // 60
    secondes = secondes % 60
    
    return f"{jours} jours, {heures:02d}h {minutes:02d}m {secondes:02d}s"


def afficher_compte_a_rebours(date_cible: datetime = DATE_CIBLE, intervalle: float = 1.0) -> None:
    """
    Affiche le compte à rebours en temps réel dans la console.
    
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
            
            # Effacer la ligne précédente et réécrire
            sys.stdout.write(f"\rTemps restant: {formater_temps_restant(temps_restant)}")
            sys.stdout.flush()
            
            time.sleep(intervalle)
    except KeyboardInterrupt:
        print("\nCompte à rebours arrêté par l'utilisateur.")


if __name__ == "__main__":
    afficher_compte_a_rebours()
