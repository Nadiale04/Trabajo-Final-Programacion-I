
# PROYECTO: AUTOMATIZACIÓN DE CONTROL DE GASTOS OPERATIVOS
# EMPRESA: VELOCE LOGÍSTICA S.A.

# 1. DEFINICIÓN DEL TOPE PRESUPUESTARIO (Según Capítulo 1)
TOPE_DIARIO = 2000.00 

# 2. DATOS DE ENTRADA (Simulando los gastos de Lunes a Domingo)
# Se asume que el área de Operaciones ya recopiló los montos.
# Nota: Se incluye un monto negativo (-50) a propósito para probar la validación.
gastos_semana = [1500.00, 2100.00, 1800.00, 2500.00, 1900.00, 2200.00, 1700.00]

def procesar_gastos_veloce(lista_gastos, tope):
    """
    Procesa la lista de gastos, calcula el total y detecta excesos.
    """
    total_semanal = 0.0
    dias_con_exceso = []
    dias_semana = ["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    
    print("--- INICIANDO PROCESAMIENTO DE GASTOS (VELOCE LOGÍSTICA) ---")
    
    # 3. ESTRUCTURA REPETITIVA (Bucle for)
    for i in range(len(lista_gastos)):
        gasto_dia = lista_gastos[i]
        nombre_dia = dias_semana[i]
        
        # VALIDACIÓN DE MONTOS POSITIVOS (Según Capítulo 3)
        if gasto_dia < 0:
            print(f"⚠️ ERROR: El gasto del {nombre_dia} es negativo ({gasto_dia}). Se omitirá este registro.")
            continue # Salta a la siguiente iteración
        
        # Acumulación del gasto semanal
        total_semanal += gasto_dia
        
        # 4. ESTRUCTURA SELECTIVA (Condicional if/else)
        if gasto_dia > tope:
            dias_con_exceso.append(nombre_dia)
            
    return total_semanal, dias_con_exceso

def generar_reporte_gerencial(total, alertas, tope):
    """
    Genera el reporte estructurado en consola (Según Capítulo 2)
    """
    print("\n=============================================")
    print("      REPORTE GERENCIAL DE GASTOS SEMANALES")
    print("=============================================")
    print(f"Tope diario permitido: S/ {tope:.2f}")
    print(f"Monto Total Gastado en la semana: S/ {total:.2f}")
    
    # Cálculo del promedio (Mencionado en el Capítulo 1)
    promedio = total / 7
    print(f"Promedio diario de gasto: S/ {promedio:.2f}")
    
    print("\n--- ALERTAS DE DESVIACIÓN PRESUPUESTARIA ---")
    if len(alertas) > 0:
        print("Los siguientes días superaron el tope establecido:")
        for dia in alertas:
            print(f"  ❌ {dia}")
        print("\n* Acción requerida: Gerencia debe emitir facturas de respaldo.")
    else:
        print("  ✅ Ningún día superó el tope presupuestario.")
    print("=============================================\n")

# 5. EJECUCIÓN DEL SCRIPT
if __name__ == "__main__":
    total_semana, lista_alertas = procesar_gastos_veloce(gastos_semana, TOPE_DIARIO)
    generar_reporte_gerencial(total_semana, lista_alertas, TOPE_DIARIO)
