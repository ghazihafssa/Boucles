nombre_secret = 37
devine = int(input("Proposer un nombre :"))
while devine != nombre_secret :
    if devine < nombre_secret :
        print("Trop petit")
    else :
        print("Trop grand")    
    devine = int(input("Proposer un autre nombre :"))   
print("Bravo, trouvé en 3 essais") 