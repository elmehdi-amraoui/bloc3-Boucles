nombre = int(input("Devinez un nombre : "))
mystere_number = 37
while nombre != mystere_number:
    if nombre > mystere_number:
        print(f"Ton nobre :{nombre}")
        print(f"Trop grand :{nombre}")
    