# Analizador Inteligente de Redes Sociales 

# PARTE A — Registro 
# Solicitar: 
# • nombre de publicación, 
# • likes, 
# • comentarios, 
# • compartidos, 
# • visualizaciones. 
# Mínimo 6 publicaciones. 

# PARTE B — Procesamiento 
# El sistema debe: 
# • calcular interacción total, 
# • ordenar publicaciones por popularidad, 
# • aplicar búsqueda lineal y binaria, 
# • usar lambda, 
# • usar map(), 
# • usar filter(), 
# • usar reduce(), 
# • detectar publicación más viral, 
# • calcular promedio de interacción, 
# • utilizar mínimo 5 funciones. 

# PARTE C — Salida 
# Mostrar: 
# • ranking de publicaciones, 
# • publicación viral, 
# • promedio general, 
# • resultados de búsqueda, 

import functools

# PARTE A — Registro 
print("Bienvenido a Instafoto")
cantidad_publicaciones = int(input("Ingresa cantidad de publicaciones (minimo 6): "))
publicaciones = []
for i in range(cantidad_publicaciones):
    print(i + 1)
    nombre = input("Nombre de publicaciOn: ")
    likes = int(input("Cantidad de likes: "))
    comentarios = int(input("Cantidad de comentarios: "))
    compartidos = int(input("Cantidad de compartidos: "))
    visualizaciones = int(input("Cantidad de visualizaciones: "))

    publicaciones.append({
        "nombre": nombre,
        "likes": likes,
        "comentarios": comentarios,
        "compartidos": compartidos,
        "visualizaciones": visualizaciones
    })

# PARTE B — Procesamiento 
# • calcular interacción total, 
def interaccion_total(publicacion):
     likes = publicacion["likes"]
     comentarios = publicacion["comentarios"]
     compartidos = publicacion["compartidos"]
     visualizaciones = publicacion["visualizaciones"]
     return functools.reduce(lambda x, y: x + y, [likes, comentarios, compartidos, visualizaciones])
    
# • ordenar publicaciones por popularidad, 
def ordenar_por_popularidad(publicaciones0):
    return sorted(publicaciones0, key=lambda p: interaccion_total(p), reverse=True)

# • detectar publicación más viral
def mas_viral(publicaciones0):
    return max(publicaciones0, key=lambda p: interaccion_total(p))

# • calcular promedio de interacción, 
def promedio_de_interacion(interacciones):
    total = functools.reduce(lambda x, y: x + y, interacciones)
    cantidad = len(publicaciones)
    return total / cantidad

# • aplicar búsqueda lineal y binaria, 
def busqueda_lineal(nombre):
    for publicacion in publicaciones:
        if publicacion["nombre"].lower() == nombre.lower():
            return [publicacion]
    return []

def busqueda_binaria(nombre):
    lista_ordenada = sorted(publicaciones, key=lambda p: p["nombre"].lower())
    inicio = 0
    fin = len(lista_ordenada) - 1
    while inicio <= fin:
        medio = (inicio + fin) // 2
        if lista_ordenada[medio]["nombre"].lower() == nombre.lower():
            return [lista_ordenada[medio]]
        elif lista_ordenada[medio]["nombre"].lower() < nombre.lower():
            inicio = medio + 1
        else:
            fin = medio - 1
    return []

# PARTE C — Salida

# # • ranking de publicaciones, 
print("\nRanking de publicaciones:")
ranking = ordenar_por_popularidad(publicaciones)
rank = 1
for publicacion in ranking:
    print(f"{rank}. {publicacion['nombre']} : {interaccion_total(publicacion)}")
    rank += 1
    
# • publicación viral, 
print("Publicacion mas viral:")
publicacion_viral = mas_viral(publicaciones)
print(f"{publicacion_viral['nombre']}")

# • promedio general, 
print("Promedio General:")
promedio_interaccion = promedio_de_interacion(interaccion_total(p) for p in publicaciones)
print(f"{promedio_interaccion}")

# • resultados de búsqueda, 
nombreDeBusqueda = input("Ingrese la publicacion a buscar: ")
resultados = busqueda_lineal(nombreDeBusqueda)
resultados_binarios = busqueda_binaria(nombreDeBusqueda)

print("Resultados busqueda ")
for resultado in resultados:
    print(f"Nombre: {resultado['nombre']} likes: {resultado['likes']} comentarios: {resultado['comentarios']} compartidos: {resultado['compartidos']} visualizaciones: {resultado['visualizaciones']} interaccion total: {interaccion_total(resultado)}")

print("Resultados busqueda binaria")
for resultado in resultados_binarios:    
    print(f"Nombre: {resultado['nombre']} likes: {resultado['likes']} comentarios: {resultado['comentarios']} compartidos: {resultado['compartidos']} visualizaciones: {resultado['visualizaciones']} interaccion total: {interaccion_total(resultado)}")





