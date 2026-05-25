# -------------------------------
# Problema 2: Menú de restaurante
# -------------------------------

# Matriz con productos: [Nombre, Categoría, Precio Base]
menu = [
    ["Hamburguesa", "Comida rápida", 18000],
    ["Pizza", "Comida rápida", 25000],
    ["Ensalada", "Saludable", 12000],
    ["Sopa", "Tradicional", 15000],
    ["Café", "Bebida", 4000],
    ["Jugo natural", "Bebida", 6000]
]

# Función para calcular precio final con promoción
def calcular_precio_final(producto, categoria_objetivo, umbral):
    nombre, categoria, precio_base = producto
    
    # Lógica de negocio:
    # Si la categoría coincide y el precio base supera el umbral → aplicar 15% descuento
    if categoria == categoria_objetivo and precio_base > umbral:
        precio_final = precio_base * 0.85
    else:
        precio_final = precio_base
    
    return precio_final

# Parámetros de la promoción
categoria_objetivo = "Comida rápida"
umbral = 20000

# Mostrar resultados
print("Menú con promoción aplicada:\n")
for producto in menu:
    nombre, categoria, precio_base = producto
    precio_final = calcular_precio_final(producto, categoria_objetivo, umbral)
    print(f"Producto: {nombre} | Categoría: {categoria} | Precio Base: ${precio_base} | Precio Final: ${precio_final:.2f}")
