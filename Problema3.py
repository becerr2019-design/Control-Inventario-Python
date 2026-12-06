inventario = [
    [101, "Arroz", 5, 20],
    [102, "Leche", 12, 10],
    [103, "Azucar", 3, 15],
    [104, "Aceite", 8, 10],
    [105, "Cafe", 20, 15]
    ]

def calcular_pedido(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad = stock_minimo - stock_actual
    else:
        cantidad = 0

    return cantidad


print("REPORTE DE REABASTECIMIENTO")
print("--------------------------------")

for articulo in inventario:
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad = calcular_pedido(stock_actual, stock_minimo)

    print("Articulo:", nombre)
    print("Cantidad a solicitar:", cantidad)
    print("--------------------------------")
