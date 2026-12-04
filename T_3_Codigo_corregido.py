
# Consulta segura de registros del sensor BME680 Omar_Capador_ 56

mapa_bme680 = {
    "0x60": {
        "registro": "Configuración de Filtro",
        "status": True,
        "calib_val": 12,
        "limit": 100
    },
    "0x61": {
        "registro": "Control de Gas",
        "status": True,
        "calib_val": 55,
        "limit": 200
    },
    "0x62": {
        "registro": "Datos de Humedad",
        "status": False,
        "calib_val": 88,
        "limit": 90
    }
}

max_consultas = 3
contador = 0

while contador < max_consultas:

    print(f"\nConsulta {contador + 1} de {max_consultas}")

    direccion = input(
        "Ingrese una dirección hexadecimal (0x60, 0x61 o 0x62): "
    )

    registro = mapa_bme680.get(direccion)

    if registro:

        print("\n=== REGISTRO ENCONTRADO ===")
        print("Dirección:", direccion)
        print("Función:", registro.get("registro"))
        print("Estado:", registro.get("status"))
        print("Valor de calibración:", registro.get("calib_val"))
        print("Límite de operación:", registro.get("limit"))

    else:

        print("\nError: la dirección ingresada no existe en la colección.")

    contador += 1

print("\nSe alcanzó el número máximo de consultas permitidas.")