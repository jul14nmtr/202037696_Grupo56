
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