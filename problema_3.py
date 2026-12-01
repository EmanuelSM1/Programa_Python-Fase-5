def calcular_cantidad_a_pedir(stock_actual, stock_minimo):
    """
    Determina la cantidad exacta a pedir para un artículo.
    Si el stock actual es menor al mínimo, retorna la diferencia;
    de lo contrario, retorna 0.
    """
    if stock_actual < stock_minimo:
        return stock_minimo - stock_actual
    else:
        return 0


def generar_informe_reabastecimiento(inventario):
    """
    Recorre la matriz de inventario e imprime el nombre de cada artículo
    junto con la cantidad que debe ser solicitada.
    """
    print("--- INFORME DE REABASTECIMIENTO ---")
    for fila in inventario:
        codigo = fila[0]
        nombre = fila[1]
        stock_actual = fila[2]
        stock_minimo = fila[3]

        cantidad_pedir = calcular_cantidad_a_pedir(stock_actual, stock_minimo)
        print(f"Artículo: {nombre} | Cantidad a solicitar: {cantidad_pedir}")


# Matriz de datos: [Código del artículo, Nombre del artículo, Stock actual, Stock mínimo requerido]
matriz_inventario = [
    ["A001", "Teclado Mecánico", 4, 10],
    ["A002", "Mouse Inalámbrico", 15, 10],
    ["A003", "Monitor 24 pulgadas", 2, 5],
    ["A004", "Cable HDMI", 20, 20],
    ["A005", "Memoria USB 64GB", 8, 12],
]

# Ejecución del programa
if __name__ == "__main__":
    generar_informe_reabastecimiento(matriz_inventario)