
# PROYECTO: SIMULADOR MUNDIAL FIFA 2026
# Todo en un solo archivo para optimización de flujo y visualización en CodeViz.



# SECCIÓN 1: GESTIÓN DE EQUIPOS (equipo.py)


def crear_equipo(nombre):
    # Retorna un diccionario con las estadísticas iniciales de un equipo.
    return {
        "nombre": nombre,
        "pj": 0, "pg": 0, "pe": 0, "pp": 0,
        "gf": 0, "gc": 0, "pts": 0
    }

def calcular_diferencia(equipo):
    # Retorna la diferencia de goles de un equipo.
    return equipo["gf"] - equipo["gc"]

def obtener_base_datos_mundial():
    # Retorna los 48 equipos clasificados distribuidos en los 12 grupos oficiales.
    return {
        "A": ["MEXICO", "SUDAFRICA", "COREA DEL SUR", "REPUBLICA CHECA"],
        "B": ["CANADA", "BOSNIA Y HERZEGOVINA", "CATAR", "SUIZA"],
        "C": ["BRASIL", "MARRUECOS", "HAITI", "ESCOCIA"],
        "D": ["ESTADOS UNIDOS", "PARAGUAY", "AUSTRALIA", "TURQUIA"],
        "E": ["ALEMANIA", "CURAZAO", "COSTA DE MARFIL", "ECUADOR"],
        "F": ["PAISES BAJOS", "JAPON", "SUECIA", "TUNEZ"],
        "G": ["BELGICA", "EGIPTO", "IRAN", "NUEVA ZELANDA"],
        "H": ["ESPAÑA", "CABO VERDE", "ARABIA SAUDITA", "URUGUAY"],
        "I": ["FRANCIA", "SENEGAL", "IRAK", "NORUEGA"],
        "J": ["ARGENTINA", "ARGELIA", "AUSTRIA", "JORDANIA"],
        "K": ["PORTUGAL", "RD CONGO", "UZBEKISTAN", "COLOMBIA"],
        "L": ["INGLATERRA", "CROACIA", "GHANA", "PANAMA"]
    }

def cargar_grupo(letra_grupo):
    # Inicializa los 4 equipos de un grupo específico.
    base_datos = obtener_base_datos_mundial()
    letra = letra_grupo.upper()
    if letra not in base_datos:
        letra = "A"
    nombres = base_datos[letra]
    return {nombre: crear_equipo(nombre) for nombre in nombres}



# SECCIÓN 2: GESTIÓN DE PARTIDOS (partido.py)


def registrar_partido(equipo_local, goles_local, equipo_visita, goles_visita):
    
    # Modifica las estadísticas de los dos equipos modificando los diccionarios por referencia.

    # Actualizar partidos jugados y goles
    equipo_local["pj"] += 1
    equipo_visita["pj"] += 1
    equipo_local["gf"] += goles_local
    equipo_local["gc"] += goles_visita
    equipo_visita["gf"] += goles_visita
    equipo_visita["gc"] += goles_local

    # Calcular puntos y resultados (Ganó, Empató, Perdió)
    if goles_local > goles_visita:
        equipo_local["pg"] += 1
        equipo_local["pts"] += 3
        equipo_visita["pp"] += 1
    elif goles_visita > goles_local:
        equipo_visita["pg"] += 1
        equipo_visita["pts"] += 3
        equipo_local["pp"] += 1
    else:
        equipo_local["pe"] += 1
        equipo_local["pts"] += 1
        equipo_visita["pe"] += 1
        equipo_visita["pts"] += 1



# SECCIÓN 3: TABLA DE POSICIONES 


def mostrar_tabla_grupo(letra_grupo, grupo_equipos):
    
    # Ordena y muestra en consola la tabla de posiciones de un grupo.
    # Criterios de desempate: Puntos -> Diferencia de Goles -> Goles a Favor.
    
    # Convertimos el diccionario en una lista para poder ordenarla
    lista_equipos = list(grupo_equipos.values())
    
    # Ordenar usando una función lambda (puntos, luego diferencia, luego goles favor)
    lista_equipos.sort(key=lambda eq: (eq["pts"], calcular_diferencia(eq), eq["gf"]), reverse=True)
    
    print(f"\n=== TABLA DE POSICIONES - GRUPO {letra_grupo.upper()} ===")
    print(f"{'Equipo':<20} | {'PJ':<2} | {'PG':<2} | {'PE':<2} | {'PP':<2} | {'GF':<2} | {'GC':<2} | {'DG':<2} | {'PTS':<3}")
    print("-" * 65)
    for eq in lista_equipos:
        dg = calcular_diferencia(eq)
        print(f"{eq['nombre']:<20} | {eq['pj']:<2} | {eq['pg']:<2} | {eq['pe']:<2} | {eq['pp']:<2} | {eq['gf']:<2} | {eq['gc']:<2} | {dg:<2} | {eq['pts']:<3}")



# SECCIÓN 4: CONTROL PRINCIPAL 

def simular_torneo():
    # Función principal que ejecuta la simulación interactiva.
    print("¡Bienvenido al Simulador del Mundial 2026!")
    letra = input("¿Qué grupo deseas simular? (A-L): ").upper()
    
    # Cargar los equipos del grupo seleccionado
    grupo = cargar_grupo(letra)
    nombres_equipos = list(grupo.keys())
    
    print(f"\n--- Simulando Partidos del Grupo {letra} ---")
    
    # Simulación simple de la Fecha 1 del grupo (Faltarían las demás fechas)
    # Partido 1: Equipo 1 vs Equipo 2
    eq1, eq2 = nombres_equipos[0], nombres_equipos[1]
    print(f"\nPartido: {eq1} vs {eq2}")
    g1 = int(input(f"Goles de {eq1}: "))
    g2 = int(input(f"Goles de {eq2}: "))
    registrar_partido(grupo[eq1], g1, grupo[eq2], g2)
    
    # Partido 2: Equipo 3 vs Equipo 4
    eq3, eq4 = nombres_equipos[2], nombres_equipos[3]
    print(f"\nPartido: {eq3} vs {eq4}")
    g3 = int(input(f"Goles de {eq3}: "))
    g4 = int(input(f"Goles de {eq4}: "))
    registrar_partido(grupo[eq3], g3, grupo[eq4], g4)
    
    # Mostrar resultados finales del grupo
    mostrar_tabla_grupo(letra, grupo)

# Esto evita que el código corra solo si lo importas desde otro lado
if __name__ == "__main__":
    simular_torneo()