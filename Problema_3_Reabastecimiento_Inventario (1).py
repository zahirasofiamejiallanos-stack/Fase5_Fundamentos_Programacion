# Nombre del estudiante: ZAHIRA SOFIA MEJIA LLANOS
# Grupo: 780
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación
# Problema 3: Reabastecimiento de inventario
# Código fuente: autoría propia

# R1. Crear la matriz con los datos de los artículos
# [Código, nombre, stock actual, stock mínimo requerido]

inventario = [
    ["A01", "Cuadernos", 15, 20],
    ["A02", "Lápices", 8, 10],
    ["A03", "Borradores", 12, 10],
    ["A04", "Sacapuntas", 5, 8],
    ["A05", "Carpetas", 30, 25]
]

# R2. Función para calcular la cantidad exacta a pedir

def calcular_cantidad_pedir(stock_actual, stock_minimo):
    if stock_actual < stock_minimo:
        cantidad_pedir = stock_minimo - stock_actual
    else:
        cantidad_pedir = 0

    return cantidad_pedir

# R3. Mostrar el nombre de cada artículo
# y la cantidad exacta que debe solicitarse

print("REABASTECIMIENTO DE INVENTARIO")
print("-----------------------------------------------")
print("{:<18} {:>15}".format(
    "Nombre del artículo", "Cantidad a solicitar"))
print("-----------------------------------------------")

for articulo in inventario:
    nombre = articulo[1]
    stock_actual = articulo[2]
    stock_minimo = articulo[3]

    cantidad_pedir = calcular_cantidad_pedir(
        stock_actual, stock_minimo)

    print("{:<18} {:>15}".format(
        nombre, cantidad_pedir))

print("-----------------------------------------------")
print("Proceso finalizado.")