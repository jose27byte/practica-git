import random

# Lista de preguntas y respuestas
preguntas = [
    {
        "pregunta": "¿Cómo inicializas un repositorio en Git?",
        "respuesta": "git init"
    },
    {
        "pregunta": "¿Cómo agregas todos los archivos al staging?",
        "respuesta": "git add ."
    },
    {
        "pregunta": "¿Cómo haces un commit con mensaje?",
        "respuesta": "git commit -m"
    },
    {
        "pregunta": "¿Cómo ves el estado del repositorio?",
        "respuesta": "git status"
    },
    {
        "pregunta": "¿Cómo ves el historial de commits?",
        "respuesta": "git log"
    },
    {
        "pregunta": "¿Cómo creas una nueva rama?",
        "respuesta": "git branch"
    },
    {
        "pregunta": "¿Cómo cambias de rama?",
        "respuesta": "git checkout"
    },
    {
        "pregunta": "¿Cómo subes cambios a GitHub?",
        "respuesta": "git push"
    },
    {
        "pregunta": "¿Cómo descargas cambios del repositorio remoto?",
        "respuesta": "git pull"
    }
]

def jugar():
    puntos = 0
    random.shuffle(preguntas)

    for p in preguntas:
        print("\n🧩 " + p["pregunta"])
        respuesta_usuario = input("👉 Tu respuesta: ").strip().lower()

        if respuesta_usuario.startswith(p["respuesta"]):
            print("✅ Correcto!")
            puntos += 1
        else:
            print(f"❌ Incorrecto. Respuesta correcta: {p['respuesta']}")

    print(f"\n🎯 Obtuviste {puntos} de {len(preguntas)} puntos")

def menu():
    while True:
        print("\n--- ENTRENADOR DE GIT ---")
        print("1. Practicar")
        print("2. Salir")

        opcion = input("Elige una opción: ")

        if opcion == "1":
            jugar()
        elif opcion == "2":
            print("👋 Bye, sigue practicando Git!")
            break
        else:
            print("❌ Opción inválida")

# Ejecutar programa
menu()