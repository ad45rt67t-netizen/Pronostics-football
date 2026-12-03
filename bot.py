
from collections import Counter

print("================================")
print("   ROBOT DE PRONOSTICS FOOTBALL")
print("================================")

historique = []

while True:
    print("\n1. Ajouter un résultat")
    print("2. Faire un pronostic")
    print("3. Voir l'historique")
    print("4. Quitter")

    choix = input("\nTon choix : ")

    if choix == "1":
        resultat = input("Entre 1, X ou 2 : ").upper()

        if resultat in ["1", "X", "2"]:
            historique.append(resultat)
            print("Résultat enregistré !")
        else:
            print("Résultat invalide.")

    elif choix == "2":
        if len(historique) < 5:
            print("Entre au moins 5 résultats.")
        else:
            statistiques = Counter(historique)
            total = len(historique)

            print("\n--- PRONOSTIC ---")

            for resultat in ["1", "X", "2"]:
                pourcentage = statistiques[resultat] / total * 100
                print(f"{resultat} : {pourcentage:.1f}%")

            prediction = statistiques.most_common(1)[0][0]
            print("\nPronostic statistique :", prediction)

    elif choix == "3":
        print("Historique :", historique)

    elif choix == "4":
        print("Robot arrêté.")
        break

    else:
        print("Choix invalide.")