# chatbot_limpieza.py

import re

# Estado global para recordar el último servicio mencionado
ultimo_servicio = None

# Función principal del chatbot
def chatbot_respuesta(mensaje):
    global ultimo_servicio
    
    # Rango de precios por servicio
    precios = {
        'comunidades': 'Entre 150€ y 300€ al mes para comunidades pequeñas de aproximadamente 10 a 20 viviendas. Incluye la limpieza de portales, escaleras, ascensores y zonas comunes.',
        'garajes': 'Entre 120€ y 250€ por limpieza. Normalmente se realiza con maquinaria especializada para eliminar polvo, aceite y suciedad acumulada.',
        'cristales': 'Entre 80€ y 150€ por servicio. Incluye ventanas de portales, rellanos y otras zonas comunes del edificio.',
        'jardines': 'Entre 100€ y 220€ al mes. Este servicio suele incluir corte de césped, poda de arbustos y limpieza de zonas verdes.',
        'profunda': 'Entre 200€ y 400€ por servicio. Se ofrece cuando la comunidad necesita una limpieza más intensiva de todas las zonas comunes.'
    }
    
    # Patrones para coincidencias más flexibles (añadidos más palabras clave)
    patrones = {
        'comunidades': r'\bcomunidad\b|\bportal\b|\bzonas comunes\b|\bestair\b|\bascensor\b|\bedificio\b|\bvivienda\b|\bpiso\b',
        'garajes': r'\bgaraje\b|\bparking\b|\bestacionamiento\b|\bgarage\b|\bcoche\b|\bauto\b|\bvehiculo\b|\bmotor\b',
        'cristales': r'\bcristal\b|\bventana\b|\bvidrio\b|\bventanas\b|\bvidrios\b|\blimpieza de ventanas\b',
        'jardines': r'\bjardin\b|\bcesped\b|\bverde\b|\bpoda\b|\barbusto\b|\bparque\b|\barea verde\b|\bexterior\b',
        'profunda': r'\bprofund\b|\bpuntual\b|\bintensiv\b|\blimpieza profunda\b|\blimpieza intensiva\b'
    }
    
    precio_patron = r'\bprecio\b|\bcost\b|\bcuesta\b|\bpresupuesto\b|\bvalor\b|\bcuanto\b|\bimporte\b|\btarifa\b'
    contacto_patron = r'\bcontacto\b|\btelefono\b|\bemail\b|\bllamar\b|\bcontactar\b'
    saludo_patron = r'\bhola\b|\bbuenas\b|\bbuenos\b|\bsaludos\b|\bbuenos dias\b|\bbuenas tardes\b'
    info_patron = r'\binfo\b|\binformacion\b|\bservicios\b|\bque ofrecen\b|\bque hacen\b'
    agente_patron = r'\bagente\b|\bhumano\b|\bpersona\b|\boperador\b'
    volver_patron = r'\bvolver\b|\batras\b|\breset\b|\breiniciar\b|\bcambiar\b'
    
    # Convertimos el mensaje a minúsculas para evitar problemas
    mensaje = mensaje.lower()

    # Función auxiliar para detectar servicio
    def detectar_servicio():
        for servicio, patron in patrones.items():
            if re.search(patron, mensaje):
                return servicio
        return None

    # Saludo inicial
    if re.search(saludo_patron, mensaje):
        ultimo_servicio = None  # Resetear estado en saludo
        return ("Hola, somos Limpiezas GO. ¿En qué podemos ayudarte?\n\n" 
                "Servicios:\n- Limpieza de comunidades\n- Limpieza de garajes\n- Mantenimiento de jardines\n- Limpieza de cristales\n- Limpieza profunda\n- Contacto\n- Hablar con un agente")

    # Manejar comandos especiales
    if re.search(info_patron, mensaje):
        ultimo_servicio = None
        return ("Nuestros servicios incluyen:\n- Limpieza de comunidades: portales, escaleras, ascensores y zonas comunes.\n- Limpieza de garajes: con maquinaria especializada.\n- Mantenimiento de jardines: corte de césped, poda y limpieza.\n- Limpieza de cristales: ventanas y zonas comunes.\n- Limpieza profunda: para limpiezas intensivas.\n- Contacto: teléfono 613512496 o email info@limpiezasgo.com\n- Hablar con un agente: para asistencia personalizada.\n\n¿Sobre cuál quieres más información o un presupuesto?")

    if re.search(agente_patron, mensaje):
        return "Para hablar con un agente humano, puedes contactar con nosotros en el teléfono 613512496 o enviar un correo a info@limpiezasgo.com"

    if re.search(volver_patron, mensaje):
        ultimo_servicio = None
        return "Conversación reiniciada. ¿En qué podemos ayudarte?\n\nServicios:\n- Limpieza de comunidades\n- Limpieza de garajes\n- Mantenimiento de jardines\n- Limpieza de cristales\n- Limpieza profunda\n- Contacto\n- Hablar con un agente"

    # Detectar si pregunta por precio
    if re.search(precio_patron, mensaje):
        if ultimo_servicio:
            respuesta_precio = precios[ultimo_servicio]
            return respuesta_precio + "\n\n¿Quieres más información? Escribe 'info' para saber acerca de nuestros servicios, o 'agente' si deseas comunicarte con un agente."
        else:
            return "Para solicitar un presupuesto necesitamos saber el tamaño de la comunidad. ¿Cuántos pisos o viviendas tiene?\n\n¿Quieres más información? Escribe 'info' para saber acerca de nuestros servicios, o 'agente' si deseas comunicarte con un agente."

    # Detectar servicio
    servicio = detectar_servicio()
    if servicio:
        ultimo_servicio = servicio
        if servicio == 'comunidades':
            return "Ofrecemos limpieza completa de comunidades: portales, escaleras, ascensores y zonas comunes.\n\n¿Quieres saber el precio? Escribe 'precio'."
        elif servicio == 'garajes':
            return "Realizamos limpieza de garajes con maquinaria especializada para eliminar polvo, aceite y suciedad.\n\n¿Quieres saber el precio? Escribe 'precio'."
        elif servicio == 'jardines':
            return "También ofrecemos mantenimiento de jardines: corte de césped, poda y limpieza de zonas verdes.\n\n¿Quieres saber el precio? Escribe 'precio'."
        elif servicio == 'cristales':
            return "Nuestro servicio de limpieza de cristales incluye ventanas de portales y zonas comunes.\n\n¿Quieres saber el precio? Escribe 'precio'."
        elif servicio == 'profunda':
            return "Ofrecemos limpieza profunda cuando la comunidad necesita una limpieza más intensiva de todas las zonas comunes.\n\n¿Quieres saber el precio? Escribe 'precio'."

    # Contacto
    if re.search(contacto_patron, mensaje):
        return "Puedes contactar con nosotros en el teléfono 613512496 o enviar un correo a info@limpiezasgo.com\n\n¿Quieres más información? Escribe 'info' para saber acerca de nuestros servicios."

    # Si no entiende la pregunta
    return "Lo siento, no he entendido tu mensaje. Puedes preguntarme por nuestros servicios o pedir un presupuesto.\n\nEscribe 'info' para ver nuestros servicios, 'volver' para reiniciar la conversación, o 'agente' para contactar con un humano."


# Simulación de conversación en consola
while True:
    
    # El usuario escribe un mensaje
    mensaje_usuario = input("Cliente: ")

    # Si el usuario escribe salir, se termina el programa
    if mensaje_usuario.lower() == "salir":
        break

    # El chatbot genera la respuesta
    respuesta = chatbot_respuesta(mensaje_usuario)

    # Mostramos la respuesta
    print("Bot:", respuesta)