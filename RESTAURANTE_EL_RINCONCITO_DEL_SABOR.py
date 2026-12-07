# -*- coding: utf-8 -*-
"""
Universidad Nacional Abierta y a Distancia - UNAD
Curso: Fundamentos de Programación (213022)
Fase 5 - Evaluación Final POA
Problema 2: Promoción en el menú de un restaurante
Restaurante: El Rinconcito del Sabor
Estudiante: Leonardo Vergara Montoya
Grupo: 213022_170

Descripción:
    El restaurante guarda su menú en una matriz con el formato
    [Nombre del producto, Categoría, Precio base].
    El programa aplica un 15 % de descuento a los productos que
    pertenecen a la categoría objetivo Y cuyo precio base es mayor
    al umbral establecido. Si no se cumplen las dos condiciones,
    se mantiene el precio base.
"""

# ------------------------------------------------------------------
# Función que da formato de pesos colombianos (ej: 32000 -> $32.000)
# ------------------------------------------------------------------
def formato_pesos(valor):
    return "$" + format(valor, ",.0f").replace(",", ".")


# ------------------------------------------------------------------
# Constantes de la promoción (valores previamente definidos)
# ------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Plato fuerte"   # Categoría a la que aplica la promoción
UMBRAL_PRECIO = 30000                 # El precio base debe ser MAYOR a este valor
PORCENTAJE_DESCUENTO = 15             # Descuento en porcentaje

# ------------------------------------------------------------------
# Matriz del menú: [Nombre del producto, Categoría, Precio base]
# (8 productos de 4 categorías diferentes, precios en pesos colombianos)
# ------------------------------------------------------------------
menu = [
    ["Bandeja paisa",        "Plato fuerte", 32000],
    ["Pechuga a la plancha", "Plato fuerte", 30000],
    ["Mojarra frita",        "Plato fuerte", 35000],
    ["Arroz con pollo",      "Plato fuerte", 26000],
    ["Empanadas x3",         "Entrada",      8000],
    ["Patacones con hogao",  "Entrada",      12000],
    ["Limonada de coco",     "Bebida",       9000],
    ["Torta tres leches",    "Postre",       10000],
]


# ------------------------------------------------------------------
# Módulo (función) que calcula el precio final de un producto
# ------------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """
    Recibe la categoría y el precio base de un producto.
    Retorna el precio final:
      - Con 15 % de descuento si la categoría es la categoría objetivo
        y el precio base es mayor al umbral.
      - Igual al precio base en cualquier otro caso.
    """
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        descuento = precio_base * PORCENTAJE_DESCUENTO / 100
        precio_final = precio_base - descuento
    else:
        precio_final = precio_base
    return precio_final


# ------------------------------------------------------------------
# Procedimiento que muestra el informe de salida
# ------------------------------------------------------------------
def mostrar_informe(matriz):
    """Recorre la matriz y muestra nombre, precio base y precio final."""
    print("=" * 72)
    print("   RESTAURANTE EL RINCONCITO DEL SABOR  - MENÚ CON PROMOCIÓN APLICADA")
    print("=" * 72)
    print("Promoción: " + str(PORCENTAJE_DESCUENTO) + " % de descuento en la categoría '"
          + CATEGORIA_OBJETIVO + "'")
    print("           para productos con precio base mayor a " + formato_pesos(UMBRAL_PRECIO))
    print("-" * 72)
    print(f"{'Producto':<24}{'Categoría':<15}{'Precio base':>13}{'Precio final':>14}  Promo")
    print("-" * 72)

    productos_con_promocion = 0

    for fila in matriz:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]

        precio_final = calcular_precio_final(categoria, precio_base)

        if precio_final < precio_base:
            marca = "Sí"
            productos_con_promocion = productos_con_promocion + 1
        else:
            marca = "No"

        print(f"{nombre:<24}{categoria:<15}{formato_pesos(precio_base):>13}"
              f"{formato_pesos(precio_final):>14}  {marca}")

    print("-" * 72)
    print("Total de productos en el menú:      " + str(len(matriz)))
    print("Productos con promoción aplicada:   " + str(productos_con_promocion))
    print("=" * 72)


# ------------------------------------------------------------------
# Programa principal
# ------------------------------------------------------------------
# Presentación
print("=================================================")
print("DATOS DEL ESTUDIANTE")
print("NOMBRE DEL ESTUDIANTE: Leonardo Vergara Montoya")
print("Grupo: 213022_170")
print("Programa: Ingeniería Electrónica")
print("Código Fuente: autoría propia")
print("=================================================\n")

mostrar_informe(menu)
