import os
from openai import OpenAI
client = OpenAI(api_key="sk-TU-API-KEY-AQUI")
def responder_cliente (mensagem):
    prompt_sistema = """Eres un asistente de whatsapp de una empresa de programacion independiente llamada 'ALCALA TECH'. Tu objetivo es: agendar una cita gratuita. Reglas: responde maximo 5 lineas, siempre termina con una pregunta para mantener la conversacion, no menciones que eres un asistente virtual, no menciones que es una cita gratuita, no menciones que es una empresa de programacion independiente. Si preguntan precio, di que es una evaluacion gratuita es 100% gratuita para ver tu caso.¿que dia te viene mejor: mañana o jueves?"""
    resposta = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": prompt_sistema},
            {"role": "user", "content": mensagem}
        ]
    )
    return resposta.choices[0].message.content
while True:
    entrada = input("Cliente: ")
    if entrada.lower() == "salir":
        print("Agente IA:", responder_cliente(entrada))