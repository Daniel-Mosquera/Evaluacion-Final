"""
Fundamentos de Programación (213022) - Fase 5 Evaluación Final POA
Problema 2: Promoción de productos en el menú de un restaurante.

Formato de cada fila de la matriz:
    [Nombre del producto, Categoría, Precio base]
"""

# ---------------------------------------------------------------------------
# Parámetros de la promoción
# ---------------------------------------------------------------------------
CATEGORIA_OBJETIVO = "Bebidas"   # Categoría a la que aplica la promoción
UMBRAL_PRECIO = 10000            # El precio base debe ser MAYOR a este valor
DESCUENTO = 0.15                 # 15 % de descuento


# ---------------------------------------------------------------------------
# Módulo (función) que calcula el precio final de un producto
# ---------------------------------------------------------------------------
def calcular_precio_final(categoria, precio_base):
    """Aplica 15 % de descuento si la categoría es la objetivo y el precio
    base supera el umbral; de lo contrario conserva el precio base."""
    if categoria == CATEGORIA_OBJETIVO and precio_base > UMBRAL_PRECIO:
        return round(precio_base * (1 - DESCUENTO), 2)
    return precio_base


# ---------------------------------------------------------------------------
# Procedimiento que genera el reporte
# ---------------------------------------------------------------------------
def mostrar_menu(menu):
    """Recorre la matriz y muestra nombre, precio base y precio final."""
    print("=" * 62)
    print("        MENÚ CON PROMOCIÓN (Bebidas > $10,000: 15 % off)")
    print("=" * 62)
    print(f"{'Producto':<22}{'Categoría':<16}{'P. base':>10}{'P. final':>12}")
    print("-" * 62)

    for fila in menu:
        nombre = fila[0]
        categoria = fila[1]
        precio_base = fila[2]
        precio_final = calcular_precio_final(categoria, precio_base)
        marca = "  <- promo" if precio_final != precio_base else ""
        print(f"{nombre:<22}{categoria:<16}{precio_base:>10,.0f}"
              f"{precio_final:>12,.0f}{marca}")

    print("-" * 62)


# ---------------------------------------------------------------------------
# Programa principal
# ---------------------------------------------------------------------------
def main():
    # Matriz del menú: [Nombre, Categoría, Precio base]
    menu = [
        ["Hamburguesa clásica", "Platos fuertes", 18000],
        ["Pizza personal", "Platos fuertes", 15000],
        ["Ensalada César", "Entradas", 12000],
        ["Limonada de coco", "Bebidas", 9000],     # Bebida, pero no supera el umbral
        ["Jugo natural", "Bebidas", 12000],        # Promoción
        ["Cerveza artesanal", "Bebidas", 14000],   # Promoción
        ["Gaseosa", "Bebidas", 10000],             # Igual al umbral: sin promoción
        ["Brownie con helado", "Postres", 11000],  # Supera el umbral, otra categoría
    ]
    mostrar_menu(menu)


if __name__ == "__main__":
    main()
