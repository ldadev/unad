# ==============================================================================
# Universidad Nacional Abierta y a Distancia (UNAD)
# Escuela de Ciencias Básicas, Tecnología e Ingeniería (ECBTI)
# Programa: Ingeniería de Sistemas
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Luis David Martinez Espinosa
# Problema Elegido: Problema 2 - Gestión de promociones en un restaurante
# ==============================================================================

"""
DESCRIPCIÓN DEL PROBLEMA 2:
Un restaurante gestiona su menú mediante una matriz con el siguiente formato:
[Nombre del producto, Categoría, Precio base]

REQUISITOS DE DESARROLLO:
1. Matriz: Crear una matriz con al menos 6 productos pertenecientes a distintas categorías.
2. Módulos: Implementar una función que calcule el precio final de cada producto.
3. Lógica de negocio:
   - Aplicar un 15% de descuento (0.15) a los productos que:
     * Pertenezcan a una categoría objetivo previamente definida, Y
     * Tengan un precio base mayor a un umbral establecido.
   - Mantener el precio base si no se cumplen ambas condiciones.
4. Salida: Mostrar el nombre del producto, su precio base y el precio final luego de aplicar la promoción.
"""

# Constantes del sistema
PORCENTAJE_DESCUENTO = 0.15  # 15% de descuento
CATEGORIA_OBJETIVO = "Plato Fuerte"  # Categoría sobre la que aplica la promoción
UMBRAL_PRECIO = 25000.0  # Umbral de precio base ($25.000 COP)


def calcular_precio_final(categoria: str, precio_base: float, cat_promocion: str, umbral: float):
    """
    Calcula el precio final y el valor del descuento aplicado a un producto.
    
    Parámetros:
        categoria (str): Categoría del producto.
        precio_base (float): Precio base del producto.
        cat_promocion (str): Categoría objetivo para aplicar el descuento.
        umbral (float): Precio base mínimo requerido para aplicar la promoción.
        
    Retorna:
        tuple: (precio_final, valor_descuento, aplico_promocion)
    """
    # Verificación de condiciones de promoción (Categoría objetivo Y Precio > Umbral)
    if categoria.strip().lower() == cat_promocion.strip().lower() and precio_base > umbral:
        valor_descuento = precio_base * PORCENTAJE_DESCUENTO
        precio_final = precio_base - valor_descuento
        aplico_promocion = True
    else:
        valor_descuento = 0.0
        precio_final = precio_base
        aplico_promocion = False

    return precio_final, valor_descuento, aplico_promocion


def mostrar_menu_inicial(matriz_menu: list):
    """
    Muestra la matriz de datos inicial del menú del restaurante.
    """
    print("\n" + "=" * 70)
    print("           MENÚ INICIAL DEL RESTAURANTE (MATRIZ DE DATOS)")
    print("=" * 70)
    print(f"{'N°':<4} | {'Producto':<22} | {'Categoría':<16} | {'Precio Base':<12}")
    print("-" * 70)
    
    for i, fila in enumerate(matriz_menu, start=1):
        nombre, categoria, precio_base = fila
        print(f"{i:<4} | {nombre:<22} | {categoria:<16} | ${precio_base:,.2f}")
    print("=" * 70)


def procesar_promociones_menu(matriz_menu: list, cat_promocion: str, umbral: float):
    """
    Recorre la matriz del menú, evalúa las condiciones de la promoción
    y muestra el informe detallado de resultados.
    """
    print("\n" + "=" * 80)
    print("       INFORME FINAL DE EVALUACIÓN DE PROMOCIONES EN EL MENÚ")
    print("=" * 80)
    print(f" Regla de Promoción Activa:")
    print(f"  • Categoría Objetivo : '{cat_promocion}'")
    print(f"  • Umbral de Precio   : Mayor a ${umbral:,.2f}")
    print(f"  • Descuento Aplicado : {PORCENTAJE_DESCUENTO * 100:.0f}%")
    print("-" * 80)
    print(f"{'Producto':<22} | {'Categoría':<14} | {'P. Base':<12} | {'P. Final':<12} | {'Estado Promoción'}")
    print("-" * 80)

    total_descuentos_otorgados = 0.0
    productos_con_descuento = 0

    for fila in matriz_menu:
        nombre, categoria, precio_base = fila
        precio_final, valor_dto, aplico = calcular_precio_final(
            categoria, precio_base, cat_promocion, umbral
        )
        
        if aplico:
            estado = f" Aplica (-${valor_dto:,.2f})"
            total_descuentos_otorgados += valor_dto
            productos_con_descuento += 1
        else:
            estado = "Sin Descuento"

        print(f"{nombre:<22} | {categoria:<14} | ${precio_base:,.2f} | ${precio_final:,.2f} | {estado}")

    print("=" * 80)
    print(" RESUMEN GENERAL:")
    print(f"  • Total productos evaluados        : {len(matriz_menu)}")
    print(f"  • Productos beneficiados           : {productos_con_descuento}")
    print(f"  • Valor total descuentos concedidos: ${total_descuentos_otorgados:,.2f}")
    print("=" * 80 + "\n")


def main():
    """
    Función principal que coordina la ejecución del programa.
    """
    # Matriz del menú del restaurante (al menos 6 productos de diferentes categorías)
    # Estructura de cada fila: [Nombre del producto, Categoría, Precio base]
    menu_restaurante = [
        ["Bandeja Paisa", "Plato Fuerte", 32000.0],
        ["Sancocho de Gallina", "Plato Fuerte", 22000.0],
        ["Lomo al Trapo", "Plato Fuerte", 38000.0],
        ["Limonada Cerezada", "Bebida", 12000.0],
        ["Jarra de Cerveza", "Bebida", 28000.0],
        ["Cazuela de Mariscos", "Plato Fuerte", 45000.0],
        ["Postre de Natas", "Postre", 14000.0],
        ["Empanadas Criollas", "Entrada", 16000.0]
    ]

    print("========================================================================")
    print(" UNAD - FUNDAMENTOS DE PROGRAMACIÓN (CURSO 213022)")
    print(" FASE 5 - EVALUACIÓN FINAL POA | PROBLEMA 2: RESTAURANTE")
    print(" Estudiante: Luis David Martinez Espinosa")
    print("========================================================================")

    # 1. Mostrar menú inicial cargado en la matriz
    mostrar_menu_inicial(menu_restaurante)

    # 2. Procesar promociones y mostrar informe de salida
    procesar_promociones_menu(menu_restaurante, CATEGORIA_OBJETIVO, UMBRAL_PRECIO)


if __name__ == "__main__":
    main()

