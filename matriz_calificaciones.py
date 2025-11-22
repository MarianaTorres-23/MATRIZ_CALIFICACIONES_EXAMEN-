num_estudiantes = int(input("¿Cuántos estudiantes hay en el grupo? "))
num_materias = int(input("¿Cuántas materias tiene el grupo? "))

calificaciones = []

print("\n--- Captura de calificaciones ---")
for i in range(num_estudiantes):
    fila = []
    print(f"\nEstudiante {i+1}:")
    for j in range(num_materias):
        while True:
            cal = float(input(f"  Calificación en materia {j+1}: "))
            if 0 <= cal <= 100:
                break
            else:
                print("  La calificación debe estar entre 0 y 100.")
        fila.append(cal)
    calificaciones.append(fila)

prom_estudiantes = [sum(fila)/num_materias for fila in calificaciones]

prom_materias = []
for j in range(num_materias):
    suma = sum(calificaciones[i][j] for i in range(num_estudiantes))
    prom_materias.append(suma / num_estudiantes)

maxima = max(max(fila) for fila in calificaciones)
minima = min(min(fila) for fila in calificaciones)

print("\nMATRIZ DE CALIFICACIONES")
print("        ", end="")

for j in range(num_materias):
    print(f" M{j+1:>5}", end="")
print()

for i in range(num_estudiantes):
    print(f"Est {i+1:<3} ", end="")
    for cal in calificaciones[i]:
        print(f"{cal:7.2f}", end="")
    print()

print("\nRESULTADOS")

print("\nPromedio por estudiante:")
for i, prom in enumerate(prom_estudiantes, start=1):
    print(f"  Estudiante {i}: {prom:.2f}")

print("\nPromedio por materia:")
for j, prom in enumerate(prom_materias, start=1):
    print(f"  Materia {j}: {prom:.2f}")

print("\nCalificación más alta:", maxima)
print("Calificación más baja:", minima)

print("\n")
