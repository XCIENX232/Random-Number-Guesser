# Citirea matricii 1
matrice1 = []
with open('matrice1.txt') as f:
    for linie in f:
        matrice1.append(list(map(int, linie.split())))

# Citirea matricii 2
matrice2 = []
with open('matrice2.txt') as f:
    for linie in f:
        matrice2.append(list(map(int, linie.split())))

# Verificăm dimensiunile pentru a putea înmulți
if len(matrice1[0]) != len(matrice2):
    raise ValueError("Numărul de coloane din matrice1 trebuie să fie egal cu numărul de linii din matrice2.")

# Înmulțirea matricelor
produs = []
for i in range(len(matrice1)):
    linie = []
    for j in range(len(matrice2[0])):
        suma = 0
        for k in range(len(matrice2)):
            suma += matrice1[i][k] * matrice2[k][j]
        linie.append(suma)
    produs.append(linie)

# Eliminarea liniilor care conțin doar zero
produs = [linie for linie in produs if any(x != 0 for x in linie)]

# Eliminarea coloanelor care conțin doar zero
if produs:  # Verificăm că produsul nu este gol
    coloane_neumplute = {j for j in range(len(produs[0])) if all(produs[i][j] == 0 for i in range(len(produs)))}
    produs_final = [[produs[i][j] for j in range(len(produs[0])) if j not in coloane_neumplute] for i in range(len(produs))]
else:
    produs_final = []

# Salvarea rezultatului
with open('produs_matrice.txt', 'w') as f:
    for linie in produs_final:
        f.write(' '.join(map(str, linie)) + '\n')
