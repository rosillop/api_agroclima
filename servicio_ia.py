import os

from google import genai


def generar_recomendacion_agronomica(lote, temperatura, humedad, estado_alerta):

    """Consulta a la API de Gemini para obtener una accion correctiva en campo."""

    clave_api = os.environ.get("GEMINI_API_KEY")

    

    if not clave_api:

        return "Modo sin IA: Configure GEMINI_API_KEY en el archivo .env."


    try:

        cliente_ia = genai.Client(api_key=clave_api)

        

        
        prompt = (
            f"Actúa como un ingeniero agrónomo especializado en exportación "
            f"de arándanos en Lambayeque, Perú. "
            f"Una cámara frigorífica reporta: Lote={lote}, "
            f"Temperatura={temperatura}°C, Humedad={humedad}%, "
            f"Estado={estado_alerta}. "

            f"Reglas estrictas de planta (OBLIGATORIAS): "
            f"<4.0°C es CONGELAMIENTO; "
            f"de 4.0°C a 6.0°C es ÓPTIMO; "
            f">6.0°C es DESCOMPOSICIÓN. "

            f"No contradigas ni modifiques estas reglas."
            f"Acepta el estado reportado (ALERTA, NORMAL, etc.) como válido, incluso si parece contradecir la clasificación térmica."
            f"No confundas ambos datos ni inventes información. "

            f"Indica la clasificación térmica y la acción correctiva correspondiente para el operario."
            f"Responde exclusivamente en español, en máximo 2 líneas, con instrucciones claras y directas."
        )


        respuesta = cliente_ia.models.generate_content(

            model="gemini-3.5-flash-lite",

            contents=prompt

        )

        return respuesta.text.strip()


    except Exception as error:

        return f"No se pudo conectar con el servicio de IA: {str(error)}"
