"""
Fase 5 - Evaluación Final POA
Curso: Fundamentos de Programación (213022)
Problema 5: Horas trabajadas por semana y clasificación de la jornada laboral
"""

# Constante: umbral de horas semanales a partir del cual hay sobretiempo
LIMITE_HORAS = 40

# Matriz: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
horas_equipo = [
    ["Ana",    8, 9, 8, 10, 8],   # 43 horas
    ["Carlos", 8, 8, 8, 8, 8],    # 40 horas
    ["Laura",  7, 8, 6, 8, 7],    # 36 horas
    ["Pedro",  9, 10, 9, 8, 9],   # 45 horas
]


def calcular_total_horas(registro):
    """Suma las horas de lunes a viernes de un recurso (omite el nombre)."""
    total = 0
    for i in range(1, len(registro)):  # índice 0 es el nombre
        total += registro[i]
    return total


def clasificar_jornada(total_horas):
    """Retorna la clasificación según el total de horas semanales."""
    if total_horas > LIMITE_HORAS:
        return "Sobretiempo"
    else:
        return "Horario estándar"


def procesar_equipo(matriz):
    """Recorre la matriz y muestra nombre, total de horas y clasificación."""
    print("=" * 52)
    print(f"{'Recurso':<12}{'Total horas':<15}{'Clasificación'}")
    print("=" * 52)
    for registro in matriz:
        nombre = registro[0]
        total = calcular_total_horas(registro)
        clasificacion = clasificar_jornada(total)
        print(f"{nombre:<12}{total:<15}{clasificacion}")
    print("=" * 52)


# Programa principal
procesar_equipo(horas_equipo)
