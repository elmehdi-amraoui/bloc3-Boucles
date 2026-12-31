nombre = int(input("Donnez un nombre :"))
etape = 0
max = nombre
depart = nombre
while nombre != 1:
    if nombre % 2 == 0:
      nombre = nombre // 2  
    else :
      nombre = nombre * 3 + 1 
    etape += 1
    if nombre > max:
       max = nombre
print(f"départ  :{depart}")
print(f"{etape} étapes, maximum : {max}")
