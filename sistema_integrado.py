MAPA_BME680 = {
    "0x60": {
        "registro": "Configuracion de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100,
    },
    "0x61": {
        "registro": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200,
    },
    "0x62": {
        "registro": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90,
    },
}

MPPT_PHOCOS = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True,
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True,
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False,
    },
}

MODBUS_TUF = {
    "0x01": {
        "nombre": "Caudal Instantaneo",
        "unit": "m3/h",
        "multiplier": 0.1,
        "modbus_type": "Holding",
    },
    "0x03": {
        "nombre": "Velocidad del Fluido",
        "unit": "m/s",
        "multiplier": 0.01,
        "modbus_type": "Input",
    },
    "0x09": {
        "nombre": "Totalizador Positivo",
        "unit": "m3",
        "multiplier": 1.0,
        "modbus_type": "Holding",
    },
}


def controlar_presion_red():
    presion = float(input("Ingrese la presion inicial (en bar): "))
    for _ in range(10):
        if presion >= 6.0:
            print("CRITICO: Ruptura inminente. Abortar.")
            break
        if presion < 2.0:
            print("Accion: Inyectando presion a la red")
            presion += 0.5
        elif 2.0 <= presion <= 4.5:
            print("Accion: Flujo nominal estabilizado")
            presion += 0.1
        else:
            print("Accion: Purga de emergencia abierta")
            presion -= 0.8


def controlar_autoclave():
    temperatura = 110
    sistema_activo = True
    contador = 0
    while sistema_activo and contador < 10:
        if temperatura > 130:
            print("ALERTA CRITICA: Parada de emergencia")
            sistema_activo = False
        elif temperatura < 115:
            print("Estado: Calentando autoclave")
            temperatura += 2
        elif 115 <= temperatura <= 121:
            print("Estado: Fase estable de esterilizacion")
            temperatura += 1
        else:
            print("Estado: Enfriamiento activo")
            print("Resistencia apagada")
            print("Valvula de alivio activada")
            temperatura -= 3
        print("Temperatura actual:", temperatura)
        contador += 1
    print("Proceso finalizado")


def controlar_destiladora():
    caudal = 10.0
    contador_turbulencia = 0
    for ciclo in range(50):
        if caudal > 25:
            contador_turbulencia += 1
            if contador_turbulencia >= 3:
                print(f"Ciclo {ciclo}: Lote descartado por turbulencia")
                break
        else:
            contador_turbulencia = 0
        if caudal < 12:
            print(f"Ciclo {ciclo}: Abriendo valvula | {caudal:.2f} L/min")
            caudal += 1.5
        elif 12 <= caudal <= 18:
            print(f"Ciclo {ciclo}: Flujo en zona optima | {caudal:.2f} L/min")
            caudal += 0.1
        else:
            print(f"Ciclo {ciclo}: Cerrando compuerta | {caudal:.2f} L/min")
            caudal -= 2.0


def controlar_baterias():
    voltios = 29
    chequeo_baterias = True
    contador = 0
    while chequeo_baterias and contador < 10:
        if voltios > 30:
            print("PELIGRO: Sobretension extrema. Fusible abierto.")
            chequeo_baterias = False
        elif voltios < 21:
            print("Proteccion: Desconexion por descarga")
            voltios += 1.0
        elif 21 <= voltios <= 27.5:
            print("Proteccion: Sistema en flotacion")
            voltios += 0.2
        else:
            print("Proteccion: Disipador termico activado")
            voltios -= 1.5
        print("Voltaje actual:", voltios)
        contador += 1


def consultar_bme680():
    max_consultas = 3
    contador = 0
    while contador < max_consultas:
        print(f"\nConsulta {contador + 1} de {max_consultas}")
        direccion = input("Direccion hex (0x60, 0x61 o 0x62): ").strip()
        registro = MAPA_BME680.get(direccion)
        if registro:
            print("Registro:", registro.get("registro"))
            print("Estado:", registro.get("status"))
            print("Calibracion:", registro.get("calib_val"))
            print("Limite:", registro.get("limit"))
        else:
            print("Error: la direccion no existe en el mapa.")
        contador += 1


def consultar_mppt():
    max_intentos = 3
    intentos = 0
    while intentos < max_intentos:
        consulta = input("\nDireccion hex (0x10, 0x11 o 0x15): ").strip()
        registro = MPPT_PHOCOS.get(consulta)
        if registro:
            print("Fuente:", registro.get("hardware_source"))
            print("Max seguro:", registro.get("max_safe_value"))
            print("Bandera:", registro.get("system_flag"))
        else:
            print("Error: la direccion ingresada no existe.")
        intentos += 1


def consultar_modbus_tuf():
    max_intentos = 5
    intentos = 0
    while intentos < max_intentos:
        entrada = input("Registro hex (ej. 0x01) o 'salir': ").strip()
        if entrada.lower() == "salir":
            print("Fin de la consulta.")
            break
        resultado = MODBUS_TUF.get(entrada)
        if resultado:
            print(f"\nRegistro {entrada} encontrado:")
            for clave, valor in resultado.items():
                print(f"  {clave}: {valor}")
        else:
            print(f"\nERROR: El registro '{entrada}' no existe.")
        intentos += 1


def contar_ciclos():
    iteraciones = 0
    while iteraciones < 5:
        print("Procesando lote de produccion...")
        iteraciones += 1


def main():
    opciones = {
        "1": ("Control presion de red", controlar_presion_red),
        "2": ("Control autoclave", controlar_autoclave),
        "3": ("Control destiladora", controlar_destiladora),
        "4": ("Control baterias", controlar_baterias),
        "5": ("Consulta BME680", consultar_bme680),
        "6": ("Consulta MPPT Phocos", consultar_mppt),
        "7": ("Consulta Modbus TUF", consultar_modbus_tuf),
        "8": ("Contar ciclos de lote", contar_ciclos),
    }
    while True:
        print("\n=== SISTEMA INTEGRADO DE CONTROL Y TELEMETRIA ===")
        for clave, (etiqueta, _) in opciones.items():
            print(f"{clave}. {etiqueta}")
        print("0. Salir")
        seleccion = input("Seleccione una opcion: ").strip()
        if seleccion == "0":
            break
        accion = opciones.get(seleccion)
        if accion:
            accion[1]()
        else:
            print("Opcion no valida.")


if __name__ == "__main__":
    main()