# Edinson Darwin Chinchilla Chinchilla
#codigo grupo: 213022_368
# Fase 5 - Evaluacion Final POA
# Problema 5: Registro de horas semanales y clasificacion de jornada

# Matriz con 4 recursos: [Nombre, Lunes, Martes, Miercoles, Jueves, Viernes]
horas_equipo = [
    ["Darwin Chinchilla", 8, 8, 9, 8, 8],
    ["Samuel Clavijo", 8, 8, 8, 8, 8],
    ["Juan José Franco", 9, 9, 8, 8, 8],
    ["Alejandro Gaona", 7, 8, 7, 8, 6]]


def calcular_y_clasificar(horas_dias):
    # Suma las horas trabajadas de lunes a viernes
    total_horas = 0
    for h in horas_dias:
        total_horas += h

    # Clasifica segun el limite de 40 horas semanales
    if total_horas > 40:
        clasificacion = "Sobretiempo"
    else:
        clasificacion = "Horario estándar"

    return total_horas, clasificacion


def mostrar_reporte(matriz):
    print("\n--- Reporte de Jornada Semanal ---")
    for recurso in matriz:
        nombre = recurso[0]
        horas_semana = recurso[1:]
        total, jornada = calcular_y_clasificar(horas_semana)
        print(f"Recurso: {nombre} | Total horas: {total} | Jornada: {jornada}")


if __name__ == "__main__":
    mostrar_reporte(horas_equipo)