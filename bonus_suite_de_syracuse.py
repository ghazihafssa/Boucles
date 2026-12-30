nombre_depart = int(input("Entrez le départ du nombre:"))
etapes = 0
maximum = nombre_depart
while nombre_depart != 1:
    if nombre_depart % 2 == 0:
        nombre_depart = nombre_depart // 2
    else:
        nombre_depart = nombre_depart * 3 + 1
    etapes = etapes + 1
    if nombre_depart > maximum:
        maximum = nombre_depart
print("Nombre d'étapes :", etapes)
print("Maximum :", maximum)
