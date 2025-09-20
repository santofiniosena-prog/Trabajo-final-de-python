# 1. Pedir cantidad de estudiantes y notas por estudiante
cantidad = int(input("¿Cuántos estudiantes deseas ingresar? "))
cantidad_notas = int(input("¿Cuántas notas deseas ingresar por estudiante? "))

# 2. Crear diccionario para guardar los estudiantes
estudiantes = {}
'''3. Recolectar datos de cada estudiante notas_est = [] crea una lista vacía para guardar las notas.
#append() agrega cada nota a la lista.
#sum(lista) / '''


for i in range(1, cantidad + 1):     #cantidad calcula el promedio for i in range(1, cantidad + 1)
                                      #👉 Repite el ciclo tantas veces como estudiantes haya, empezando en 1 y terminando en cantidad
    print(f"\nEstudiante número {i}:")
    nombre = input("Nombre: ")

    notas_est = []  # Lista para guardar las notas
    for j in range(1, cantidad_notas + 1):
        nota = float(input(f"Ingrese la nota {j}: "))
        notas_est.append(nota)

    promedio_est = sum(notas_est) / cantidad_notas  # Calcular promedio
    estudiantes[i] = (nombre, promedio_est)  # Guardar en el diccionario

# 4. Calcular estadísticas generales 
notas = [prom for (_, prom) in estudiantes.values()]
promedio_general = sum(notas) / len(notas)
nota_mayor = max(notas)
nota_menor = min(notas)

# 5. Evaluar si cada estudiante aprobó
resultados = {}
for id_est, (nombre, promedio_est) in estudiantes.items():
    if promedio_est >= 3.0:
        resultados[nombre] = "Aprobado"
    else:
        resultados[nombre] = "Reprobado"

# 6. Mostrar los resultados
print("\n--- Resultados de notas ---")
print(f"Promedio general de notas: {round(promedio_general, 2)}")
print(f"Nota mayor: {round(nota_mayor, 2)}")
print(f"Nota menor: {round(nota_menor, 2)}")
print("\nEstado de cada estudiante:")

for _, (nombre, promedio_est) in estudiantes.items():
    estado = "Aprobado" if promedio_est >= 3.0 else "Reprobado"
    print(f"{nombre}: {estado} (Promedio: {round(promedio_est, 2)})")