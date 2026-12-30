#Pour l’exemple du total, 
# écris sur papier
#  la valeur de n et de total à chaque
#  tour, avant de lancer le code.
#tour 1 => total 1
#tour 2 => total 3
#tour 3 => total 6

#2.Dans l’exemple du while, enlève n = n + 1. Que va-t-il se passer ?
#Cette augmentation de n = n + 1 permet d'éviter la boucle infinie

#3.De 1 à 10 : saute 4 avec continue et arrête-toi à 8 avec break. Écris ce qui va s’afficher avant de lancer.

#(1,2,3,5,6,7,8,9) => pour "continue"
# pour "break" en 8 => (1,2,3,4,5,6,7)

#Avec while True, demande un mot encore et encore, jusqu’à ce que l’on tape « stop ». Sors avec break.
mot = input("Saisir stop pour quitter : ")
while True:
    if mot == "stop":
        break
print("Vous avez écrit :", mot , " , Programme arrêté")
