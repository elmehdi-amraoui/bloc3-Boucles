hauteur = int(input("Donnez la hauteur du sapin : "))
print(f"hauteur : {hauteur}")
for n in range(hauteur):
    espace = hauteur - n - 1
    etoile = 2 * n + 1
    print(" " * espace , "*" * etoile)




