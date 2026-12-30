for n in range(1,4):
    print(f"Tour : {n}")
for n in range(0,4):
    print(f"tour : {n+1}")
for n in range(1,4):
    print(f"tour : {n+1}")
total = 0
for n in range(1,4):
    total += n
    print(f"tour {n} total {total}")
n = 1
while n <= 3:
     n = n + 1
     print("n à la sortie :", n)
"""mot = input("tapper un mot :")
while mot != "stop":
    if mot == "stop":
        break
    else:
        mot = input("tapper un mot :")
        print("Bravo vous avez tappez stop")"""
mot = input("tapper un mot :")
while True:
    if mot == "stop":
        break
    else:
        mot = input("tapper un mot :")
        print(f"Bravo vous avez tappez {mot}")

        