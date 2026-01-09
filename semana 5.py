"""
Programa: Gestor Básico de Información de Estudiantes

Funcionalidad:
Este programa permite gestionar información básica de estudiantes, incluyendo:
- Agregar nuevos estudiantes con sus datos (nombre, edad, calificaciones)
- Calcular el promedio de calificaciones
- Determinar si el estudiante aprueba (promedio >= 6.0)
- Mostrar información completa del estudiante

Tipos de datos utilizados:
- string: para nombres y códigos
- integer: para edades y cantidad de materias
- float: para calificaciones y promedios
- boolean: para estado de aprobación
- list: para almacenar calificaciones
"""

def agregar_estudiante():
    """
    Solicita al usuario los datos de un estudiante y los almacena en un diccionario.
    
    Returns:
        dict: Diccionario con la información del estudiante
    """
    print("\n" + "="*50)
    print("AGREGAR NUEVO ESTUDIANTE")
    print("="*50)
    
    # Tipos de datos: string
    nombre_completo = input("Ingrese el nombre completo del estudiante: ")
    codigo_estudiante = input("Ingrese el código del estudiante: ")
    
    # Tipo de dato: integer
    edad_estudiante = int(input("Ingrese la edad del estudiante: "))
    
    # Tipo de dato: integer
    cantidad_materias = int(input("¿Cuántas materias tiene el estudiante? "))
    
    # Tipo de dato: list (contiene floats)
    lista_calificaciones = []
    print("\nIngrese las calificaciones del estudiante (0.0 a 10.0):")
    
    for i in range(cantidad_materias):
        while True:
            try:
                # Tipo de dato: float
                calificacion = float(input(f"Calificación {i+1}: "))
                if 0.0 <= calificacion <= 10.0:
                    lista_calificaciones.append(calificacion)
                    break
                else:
                    print("Error: La calificación debe estar entre 0.0 y 10.0")
            except ValueError:
                print("Error: Ingrese un número válido")
    
    # Crear diccionario con todos los datos del estudiante
    informacion_estudiante = {
        "nombre": nombre_completo,
        "codigo": codigo_estudiante,
        "edad": edad_estudiante,
        "calificaciones": lista_calificaciones,
        "cantidad_materias": cantidad_materias
    }
    
    print(f"\nEstudiante '{nombre_completo}' agregado exitosamente!")
    return informacion_estudiante

def calcular_promedio(lista_calificaciones):
    """
    Calcula el promedio de una lista de calificaciones.
    
    Args:
        lista_calificaciones (list): Lista de calificaciones (float)
    
    Returns:
        float: Promedio de las calificaciones
    """
    if not lista_calificaciones:
        return 0.0
    
    # Tipo de dato: float
    suma_calificaciones = sum(lista_calificaciones)
    promedio = suma_calificaciones / len(lista_calificaciones)
    
    return round(promedio, 2)

def determinar_aprobacion(promedio_calificaciones):
    """
    Determina si un estudiante aprueba basado en su promedio.
    
    Args:
        promedio_calificaciones (float): Promedio del estudiante
    
    Returns:
        bool: True si aprueba, False si no
    """
    # Tipo de dato: boolean
    # Umbral de aprobación: 6.0
    return promedio_calificaciones >= 6.0

def mostrar_informacion_estudiante(informacion_estudiante):
    """
    Muestra toda la información de un estudiante de forma organizada.
    
    Args:
        informacion_estudiante (dict): Diccionario con la información del estudiante
    """
    print("\n" + "="*60)
    print("INFORMACIÓN DEL ESTUDIANTE")
    print("="*60)
    
    # Mostrar información básica
    print(f"Nombre: {informacion_estudiante['nombre']}")
    print(f"Código: {informacion_estudiante['codigo']}")
    print(f"Edad: {informacion_estudiante['edad']} años")
    print(f"Materias inscritas: {informacion_estudiante['cantidad_materias']}")
    
    # Mostrar calificaciones individuales
    print("\nCalificaciones por materia:")
    for i, calificacion in enumerate(informacion_estudiante['calificaciones'], 1):
        print(f"   Materia {i}: {calificacion:.1f}")
    
    # Calcular y mostrar promedio
    promedio_estudiante = calcular_promedio(informacion_estudiante['calificaciones'])
    print(f"\nPromedio general: {promedio_estudiante:.2f}")
    
    # Determinar y mostrar estado de aprobación
    # Tipo de dato: boolean almacenado en una variable
    estado_aprobacion = determinar_aprobacion(promedio_estudiante)
    
    if estado_aprobacion:
        print("Estado: APROBADO")
    else:
        print("Estado: REPROBADO")
    
    print("="*60)

def ejecutar_programa():
    """
    Función principal que coordina la ejecución del programa.
    """
    print("BIENVENIDO AL GESTOR DE INFORMACIÓN DE ESTUDIANTES")
    print("Este programa le permite gestionar datos académicos de estudiantes.\n")
    
    # Lista para almacenar múltiples estudiantes
    lista_estudiantes = []
    
    # Variable para controlar el ciclo principal
    # Tipo de dato: boolean
    programa_activo = True
    
    while programa_activo:
        print("\n" + "-"*40)
        print("MENÚ PRINCIPAL")
        print("-"*40)
        print("1. Agregar nuevo estudiante")
        print("2. Ver información de todos los estudiantes")
        print("3. Buscar estudiante por código")
        print("4. Ver estadísticas generales")
        print("5. Salir")
        
        opcion = input("\nSeleccione una opción (1-5): ")
        
        if opcion == "1":
            # Agregar nuevo estudiante
            nuevo_estudiante = agregar_estudiante()
            lista_estudiantes.append(nuevo_estudiante)
            
        elif opcion == "2":
            # Mostrar información de todos los estudiantes
            if not lista_estudiantes:
                print("\nNo hay estudiantes registrados.")
            else:
                print(f"\nEstudiantes registrados: {len(lista_estudiantes)}")
                for estudiante in lista_estudiantes:
                    mostrar_informacion_estudiante(estudiante)
                    
        elif opcion == "3":
            # Buscar estudiante por código
            if not lista_estudiantes:
                print("\nNo hay estudiantes registrados.")
            else:
                codigo_buscar = input("\nIngrese el código del estudiante a buscar: ")
                estudiante_encontrado = None
                
                for estudiante in lista_estudiantes:
                    if estudiante['codigo'] == codigo_buscar:
                        estudiante_encontrado = estudiante
                        break
                
                if estudiante_encontrado:
                    mostrar_informacion_estudiante(estudiante_encontrado)
                else:
                    print(f"\nNo se encontró ningún estudiante con el código '{codigo_buscar}'")
                    
        elif opcion == "4":
            # Mostrar estadísticas generales
            if not lista_estudiantes:
                print("\nNo hay estudiantes registrados.")
            else:
                print("\n" + "="*50)
                print("ESTADÍSTICAS GENERALES")
                print("="*50)
                
                # Variables para estadísticas
                total_estudiantes = len(lista_estudiantes)
                suma_total_promedios = 0.0
                estudiantes_aprobados = 0
                
                for estudiante in lista_estudiantes:
                    promedio = calcular_promedio(estudiante['calificaciones'])
                    suma_total_promedios += promedio
                    
                    if determinar_aprobacion(promedio):
                        estudiantes_aprobados += 1
                
                # Tipo de dato: float para el promedio general
                promedio_general = suma_total_promedios / total_estudiantes if total_estudiantes > 0 else 0.0
                porcentaje_aprobados = (estudiantes_aprobados / total_estudiantes) * 100
                
                print(f"Total de estudiantes: {total_estudiantes}")
                print(f"Promedio general del grupo: {promedio_general:.2f}")
                print(f"Estudiantes que aprueban: {estudiantes_aprobados} ({porcentaje_aprobados:.1f}%)")
                print(f"Estudiantes que reprueban: {total_estudiantes - estudiantes_aprobados}")
                print("="*50)
                
        elif opcion == "5":
            # Salir del programa
            print("\n" + "="*40)
            print("¡Gracias por usar el gestor de estudiantes!")
            print(f"Total de estudiantes gestionados: {len(lista_estudiantes)}")
            print("="*40)
            programa_activo = False
            
        else:
            print("\nOpción no válida. Por favor, seleccione una opción del 1 al 5.")

# Punto de entrada del programa
if __name__ == "__main__":
    try:
        ejecutar_programa()
    except KeyboardInterrupt:
        print("\n\nPrograma interrumpido por el usuario.")
    except Exception as e:
        print(f"\nError inesperado: {e}")