# PROYECTO: AUTOMATIZACIÓN DE CONTROL DE GASTOS OPERATIVOS
# EMPRESA: VELOCE LOGÍSTICA S.A.

def calcular_gastos_diarios(combustible, peajes):
    gastos_diarios = [0]*len(combustible)
    for i in range(len(combustible)):
        gastos_diarios[i]=(combustible[i] + peajes[i])
    return gastos_diarios

def calcular_total(gastos):
    total = 0
    for i in range(len(gastos)):
        total = total + gastos[i]
    return total

def calcular_promedio(gastos):
    promedio = calcular_total(gastos) / len(gastos)
    return promedio

def detectar_alertas(gastos, tope):
    excesos = [0]*len(gastos)
    for i in range(len(gastos)):
        if gastos[i] > tope:
            excesos[i] = gastos[i] - tope
    return excesos

def mostrar_reporte(dias,combustible, peajes, gastos, tope):
    excesos =detectar_alertas(gastos, tope)

    #Contar cuántos días superaron el tope
    cantidad_alertas = 0
    for i in range(0,len(excesos),1):
        if excesos[i] > 0:
            cantidad_alertas = cantidad_alertas + 1

    print("=" * 50)
    print("REPORTE SEMANAL DE GASTOS-VELOCE LOGÍSTICA S.A.")
    print("=" * 50)
    print(f"Total combustible                 : S/ {calcular_total(combustible):,.2f}")
    print(f"Total peajes                      : S/ {calcular_total(peajes):,.2f}")
    print(f"Total gastado en la semana        : S/ {calcular_total(gastos):,.2f}")
    print(f"Promedio diario                   : S/ {calcular_promedio(gastos):,.2f}")
    print(f"Tope diario permitido             : S/ {tope:,.2f}")

    if cantidad_alertas==0:
        print("Ningún día superó el tope. No se requieren facturas de respaldo.")
    else:
        print("ALERTA:", cantidad_alertas, "día(s) superaron el tope:")
        for i in range(0,len(excesos),1):
            if excesos[i] > 0:
                print(f"  - {dias[i]}: S/ {gastos[i]:,.2f} (excede por S/ {excesos[i]:,.2f})")
        print("Gerencia debe emitir las facturas de respaldo de estos días.")

def main():
    #Datos de entrada
    dias=["Lunes", "Martes", "Miércoles", "Jueves", "Viernes", "Sábado", "Domingo"]
    combustible=[1500.50, 1750.00, 1600.75, 1900.20, 1500.00, 1300.30, 900.00]
    peajes=[350.00, 460.00, 375.00, 440.00, 390.00, 320.00, 250.00]
    tope_diario=2000.00

    # Proceso
    gastos=calcular_gastos_diarios(combustible, peajes)
    mostrar_reporte(dias,combustible, peajes, gastos, tope_diario)

main()