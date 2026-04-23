# Conjunto

conjunto_a = {1, 2, 3, 4}
conjunto_b = {3, 4, 5, 6}

# União (juntar os dois conjuntos)
uniao = conjunto_a | conjunto_b
print(uniao) # {1, 2, 3, 4, 5, 6}

# Intersecção (Juntas em comum)
gremio = conjunto_a & conjunto_b
print(gremio) # {3, 4}

# Diferença (elementos que estão no conjunto a, mas nn no b)
difer = conjunto_a - conjunto_b
print(difer) # {1, 2}

# Diferença simetrica (elementos que estão em ambos, não são exibidos)
difer_sim = conjunto_a ^ conjunto_b
print(difer_sim) # {1, 2, 5, 6}

