# ==============================================================================
# Universidad Nacional Abierta y a Distancia - UNAD
# Curso: Fundamentos de Programación (Código: 213022)
# Fase 5 - Evaluación Final POA
# Estudiante: Maryuri
# Problema seleccionado: Problema 5 - Cálculo de horas semanales y clasificación de jornada
# ==============================================================================

# Definimos la función principal que evaluará las horas trabajadas de un recurso
def evaluar_jornada_recurso(fila_recurso):
    """
    Calcula el total de horas semanales trabajadas por un recurso
    y clasifica su jornada laboral según el umbral de 40 horas.
    """
    # Extraemos el nombre del recurso ubicado en la primera posición (índice 0) de la fila
    nombre_recurso = fila_recurso[0]
    
    # Inicializamos en cero la variable acumuladora para sumar las horas de lunes a viernes
    total_horas = 0
    
    # Recorremos mediante un ciclo for las posiciones 1 a 5 (Lunes a Viernes) de la fila
    for indice_dia in range(1, len(fila_recurso)):
        # Sumamos al acumulador las horas trabajadas en el día actual
        total_horas = total_horas + fila_recurso[indice_dia]
    
    # Aplicamos la estructura condicional para clasificar la jornada laboral
    if total_horas > 40:
        # Si el total semanal supera las 40 horas, asignamos la etiqueta "Sobretiempo"
        clasificacion = "Sobretiempo"
    else:
        # Si el total es menor o igual a 40 horas, asignamos la etiqueta "Horario estándar"
        clasificacion = "Horario estándar"
        
    # Retornamos el nombre del recurso, la suma total de horas y su clasificación
    return nombre_recurso, total_horas, clasificacion


# Definimos un procedimiento para procesar toda la matriz y mostrar el informe en pantalla
def generar_informe_equipo(matriz_horas):
    """
    Recorre la matriz de registros del equipo, invoca la función de cálculo
    para cada recurso e imprime los resultados de forma organizada.
    """
    # Imprimimos un encabezado descriptivo del reporte de salida
    print("=" * 65)
    # Mostramos el título del informe en consola
    print("INFORME SEMANAL DE HORAS TRABAJADAS Y CLASIFICACIÓN DE JORNADA")
    # Imprimimos una línea separadora para mejorar la lectura visual
    print("=" * 65)
    
    # Recorremos cada fila (recurso) dentro de la matriz bidimensional
    for fila in matriz_horas:
        # Llamamos a la función evaluar_jornada_recurso y desempaquetamos sus tres resultados
        nombre, horas_semanales, estado_jornada = evaluar_jornada_recurso(fila)
        # Imprimimos el nombre del recurso, el total de horas y su clasificación final
        print(f"Recurso: {nombre:<15} | Total horas: {horas_semanales:>4} h | Jornada: {estado_jornada}")
        
    # Imprimimos una línea final de cierre del informe
    print("=" * 65)


# ==============================================================================
# BLOQUE PRINCIPAL DE EJECUCIÓN
# ==============================================================================

# Creamos la matriz bidimensional con 4 recursos y sus horas de Lunes a Viernes
# Formato de cada fila: [Nombre del recurso, Lunes, Martes, Miércoles, Jueves, Viernes]
matriz_equipo = [
    ["Camila", 8, 9, 8.5, 9, 8],     # Suma = 42.5 horas -> Sobretiempo
    ["Andrés", 8, 8, 8, 8, 8],       # Suma = 40.0 horas -> Horario estándar
    ["Valeria", 7.5, 8, 7, 8, 7.5],  # Suma = 38.0 horas -> Horario estándar
    ["Mateo", 9, 9.5, 8.5, 9, 8.5]   # Suma = 44.5 horas -> Sobretiempo
]

# Verificamos que el archivo se esté ejecutando directamente como programa principal
if __name__ == "__main__":
    # Invocamos el procedimiento principal pasando la matriz del equipo como argumento
    generar_informe_equipo(matriz_equipo)
