# Nombre del estudiante: Luis Gilberto Garcia Acosta
# Grupo: 213022_656
# Programa: AUDITORIA Y CONTROL
# Código Fuente: Autoría propia
# PROBLEMA 3 - CONTROL DE INVENTARIO

# Matriz con la información de los artículos
# Formato:
# [Código, Nombre, Stock Actual, Stock Mínimo]

inventario = [
    [101, "Queso", 5, 10],
    [102, "Salsa de tomate", 12, 10],
    [103, "Jamón", 3, 8],
    [104, "Harina", 15, 10],
    [105, "Pepperoni", 2, 6]
]

# FUNCIÓN PARA CALCULAR LA CANTIDAD A PEDIR

def calcular_pedido(stock_actual, stock_minimo):

    # Si el stock actual es menor al mínimo
    if stock_actual < stock_minimo:

        # Se calcula la diferencia
        pedido = stock_minimo - stock_actual

    else:
        # Si el stock es suficiente
        pedido = 0

    # Retorna la cantidad a pedir
    return pedido


# MOSTRAR LISTA DE PEDIDOS

print("LISTA DE REABASTECIMIENTO")
print("--------------------------")

# Recorrer toda la matriz
for articulo in inventario:

    # Guardar cada dato en variables
    codigo = articulo[0]
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    # Llamar la función
    cantidad_pedir = calcular_pedido(stock_actual, stock_minimo)

    # Mostrar resultados
    print("Código:", codigo)
    print("Artículo:", nombre)
    print("Stock actual:", stock_actual)
    print("Stock mínimo:", stock_minimo)
    print("Cantidad a pedir:", cantidad_pedir)
    print("--------------------------")