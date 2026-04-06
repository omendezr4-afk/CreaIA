# inventario = [
#     [10, 4, 8],
#     [5, 12, 3],
#     [7, 20, 6]
# ]

# total = sum(fruta for estante in inventario for fruta in estante if fruta > 5 and fruta % 2 == 0)
# print(total)

precios_pasillos = [
    [10.0, 55.0, 20.0],
    [45.0, 80.0, 12.0],
    [100.0, 30.0, 48.0]
]

incremento = 0.10

for i in range(len(precios_pasillos)):
    for j in range(len(precios_pasillos[i])):
        if precios_pasillos[i][j] < 50:
            precios_pasillos[i][j] = round(precios_pasillos[i][j] * (1 + incremento), 2)

print("Precios finales:")
for fila in precios_pasillos:
    print(fila)