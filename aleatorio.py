import random

# Definindo os intervalos de valores
valores = list(range(15, 70))  # Valores entre 20 e 40 (inclusivos)

# Gerando a lista com valores aleatórios
lista = [random.choice(valores) for _ in range(100)]

# Embaralhando a lista para garantir aleatoriedade
random.shuffle(lista)

# Imprimindo a lista
print(lista)
