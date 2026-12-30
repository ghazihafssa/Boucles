hauteur = int(input("Saisir la hauteur:"))
i = 1
while i <= hauteur:
    print(" " * (hauteur - i) + "*" * (2 * i - 1))
    i = i + 1