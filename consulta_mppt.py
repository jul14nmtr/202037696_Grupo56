mppt_phocos = {
    "0x10": {
        "hardware_source": "PV_ARRAY",
        "max_safe_value": 150.0,
        "system_flag": True
    },
    "0x11": {
        "hardware_source": "BATTERY",
        "max_safe_value": 60.0,
        "system_flag": True
    },
    "0x15": {
        "hardware_source": "LOAD_RELAY",
        "max_safe_value": 20.0,
        "system_flag": False
    }
}

intentos = 0
MAX_INTENTOS = 3

while intentos < MAX_INTENTOS:

    consulta = input(
        "\nIngrese una dirección hexadecimal (0x10, 0x11 o 0x15): "
    )

    registro = mppt_phocos.get(consulta)

    if registro:
        print("\nRegistro encontrado:")
        print(f"Hardware Source: {registro.get('hardware_source')}")
        print(f"Max Safe Value: {registro.get('max_safe_value')}")
        print(f"System Flag: {registro.get('system_flag')}")
    else:
        print("\nError: la dirección ingresada no existe.")

    intentos += 1

print("\nLímite de consultas alcanzado.")