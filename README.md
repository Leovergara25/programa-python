# Fase 5 – Evaluación Final POA · Problema 2

**UNAD · Fundamentos de Programación (213022)**

Promoción en el menú del restaurante **El Rinconcito del Sabor**, resuelta en Python con el enfoque estructurado.

## Descripción

El menú se guarda en una matriz con el formato `[Nombre del producto, Categoría, Precio base]`.
El programa aplica un **15 % de descuento** a los productos que cumplen **las dos** condiciones:

- pertenecen a la categoría objetivo (`"Plato fuerte"`), y
- tienen un precio base **mayor** al umbral (`$30.000`).

Si no se cumplen las dos condiciones, el producto conserva su precio base.

## Estructura de la solución

| Elemento | Descripción |
|---|---|
| `CATEGORIA_OBJETIVO`, `UMBRAL_PRECIO`, `PORCENTAJE_DESCUENTO` | Constantes de la promoción |
| `menu` | Matriz con 8 productos de 4 categorías |
| `calcular_precio_final(categoria, precio_base)` | Función que retorna el precio final |
| `mostrar_informe(matriz)` | Recorre la matriz e imprime el informe |

## Cómo ejecutarlo

```bash
python RESTAURANTE_EL_RINCONCITO_DEL_SABOR.py
```

## Resultado esperado

| Producto | Precio base | Precio final |
|---|---:|---:|
| Bandeja paisa | $32.000 | $27.200 |
| Pechuga a la plancha | $30.000 | $30.000 |
| Mojarra frita | $35.000 | $29.750 |
| Arroz con pollo | $26.000 | $26.000 |
| Empanadas x3 | $8.000 | $8.000 |
| Patacones con hogao | $12.000 | $12.000 |
| Limonada de coco | $9.000 | $9.000 |
| Torta tres leches | $10.000 | $10.000 |
