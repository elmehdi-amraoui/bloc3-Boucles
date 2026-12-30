"""mystere_number = 37
nbr_essais = 0
while True:
    nombre = int(input("Devinez un nombre : "))
    nbr_essais +=1
    if nombre > mystere_number:
        print(f"Ton nombre :{nombre}")
        print(f"Trop grand ")
    elif nombre < mystere_number:
        print(f"Ton nombre :{nombre}")
        print(f"Trop petit")
    else:
        print(f"Bravo, trouvé en {nbr_essais} essais")
        break"""

mystere_number = 37
nbr_essais = 0
nombre = int(input("Devinez un nombre : "))
while nombre != mystere_number:
    if nombre > mystere_number:
        print(f"Ton nombre :{nombre}")
        print("Trop grand ")
    else: 
        print(f"Ton nombre :{nombre}")
        print("Trop petit")
    nombre = int(input("Devinez un nombre : "))
    nbr_essais += 1
nbr_essais += 1
print(f"Bravo, trouvé en {nbr_essais} essais")
        
    
    

    