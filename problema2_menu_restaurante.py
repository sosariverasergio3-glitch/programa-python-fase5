def calcular_precio_final(producto, categoria_objetivo, umbral_precio, descuento=0.15):
    """
    Calcula el precio final de un producto del menú.
    Aplica el descuento solo si pertenece a la categoría objetivo y su precio base
    es estrictamente mayor al umbral establecido.
    """
    _, categoria, precio_base = producto

    if categoria == categoria_objetivo and precio_base > umbral_precio:
        precio_final = precio_base * (1 - descuento)
    else:
        precio_final = precio_base

    return round(precio_final, 2)


def mostrar_menu_promocional(menu, categoria_objetivo, umbral_precio):
    """Muestra el listado de productos con su precio base y precio final."""
    print("=" * 68)
    print(f"{'PRODUCTO':<24} {'PRECIO BASE':>14} {'PRECIO FINAL':>14} {'PROMO':>12}")
    print("=" * 68)

    for producto in menu:
        nombre, categoria, precio_base = producto
        precio_final = calcular_precio_final(producto, categoria_objetivo, umbral_precio)
        aplica_promo = "SÍ (15%)" if precio_final < precio_base else "NO"

        print(f"{nombre:<24} ${precio_base:>13.2f} ${precio_final:>13.2f} {aplica_promo:>12}")

    print("=" * 68)


def main():
    # Matriz: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Ejecutiva", "Platos Fuertes", 28000],
        ["Lomo a la Plancha", "Platos Fuertes", 36000],
        ["Sopa del Día", "Entradas", 12000],
        ["Empanadas x4", "Entradas", 14000],
        ["Jugo Natural", "Bebidas", 7000],
        ["Limonada Cerezada", "Bebidas", 9500],
        ["Flan de Caramelo", "Postres", 8500],
    ]

    categoria_objetivo = "Platos Fuertes"
    umbral_precio = 25000

    print(f"Promoción activa: 15% de descuento en '{categoria_objetivo}' con precio base > ${umbral_precio}\n")
    mostrar_menu_promocional(menu_restaurante, categoria_objetivo, umbral_precio)


if __name__ == "__main__":
    main()
