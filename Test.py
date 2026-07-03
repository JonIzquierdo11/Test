nombre = input("Ingrese su nombre: ")
print("Hola, " + nombre +"! Bienvenido al test.")
gmail = input("Ingrese su correo electrónico: ")
print("Enviando correo de confirmación a " + gmail + "...")
confirmacion_numero = 1234
Confirmacion = int(input("Ingrese el codigo de confirmación enviado a su correo: "))
if Confirmacion == confirmacion_numero:
    print("Codigo de confirmación correcto. ¡Bienvenido, " + nombre + "!")
    eleccion = input("¿Desea continuar con el test? (si/no): ")
    if eleccion.lower() == "si":
        print("Continuando con el test...")
#Pregunta 1
        print("Pregunta 1: ¿Qué te guía más, los objetivos o las personas?")
        respuesta1 = input("Ingrese su respuesta: ")
        posibles_respuestas1_objetivos = ["objetivos","los objetivos",]
        posibles_respuestas1_personas = ["personas","las personas"]
        if respuesta1.lower() in posibles_respuestas1_objetivos:
            print("Esta respuesta indica que eres una persona con una personalidad roja o azul")
        elif respuesta1.lower() in posibles_respuestas1_personas:
            print("Esta respuesta indica que eres una persona con una personalidad verde o amarilla")
        else:
            print("Respuesta no válida")
#Pregunta 2
        print("Pregunta 2: ¿Eres más extrovertido o introvertido?")
        respuesta2 = input("Ingrese su respuesta: ")
        posibles_respuestas2_extrovertido = ["extrovertido","soy extrovertido"]
        posibles_respuestas2_introvertido = ["introvertido","soy introvertido"]
        if respuesta2.lower() in posibles_respuestas2_extrovertido:
            print("Esta respuesta indica que eres una persona con una personalidad roja o amarilla")
        elif respuesta2.lower() in posibles_respuestas2_introvertido:
            print("Esta respuesta indica que eres una persona con una personalidad verde o azul")
        else:
            print("Respuesta no válida")
#Pregunta 3
        print("Pregunta 3: ¿Te mueves maás por Lógica o Emoción?")
        respuesta3 = input("Ingrese su respuesta: ")
        posibles_respuestas3_logica = ["lógica","soy lógico", "logica","soy logico"]
        posibles_respuestas3_emocion = ["emoción","soy emocional", "emocion","soy emotivo"]
        if respuesta3.lower() in posibles_respuestas3_logica:
            print("Esta respuesta indica que eres una persona con una personalidad roja o azul")
        elif respuesta3.lower() in posibles_respuestas3_emocion:
            print("Esta respuesta indica que eres una persona con una personalidad verde o amarilla")
        else:
            print("Respuesta no válida")
#resultado final
        print("Gracias por completar el test, " + nombre + "!")
        print("Según tus respuestas, tu personalidad es: ")
        if respuesta1.lower() in posibles_respuestas1_objetivos and respuesta2.lower() in posibles_respuestas2_extrovertido and respuesta3.lower() in posibles_respuestas3_logica:
            Personalidad = "Roja"
        elif respuesta1.lower() in posibles_respuestas1_objetivos and respuesta2.lower() in posibles_respuestas2_introvertido and respuesta3.lower() in posibles_respuestas3_logica:
            Personalidad = "Azul"
        elif respuesta1.lower() in posibles_respuestas1_personas and respuesta2.lower() in posibles_respuestas2_extrovertido and respuesta3.lower() in posibles_respuestas3_logica:
            Personalidad = "Amarilla"
        elif respuesta1.lower() in posibles_respuestas1_personas and respuesta2.lower() in posibles_respuestas2_introvertido and respuesta3.lower() in posibles_respuestas3_logica:
            Personalidad = "Verde"
        else:
            print("No se pudo determinar tu personalidad.")
        print(Personalidad)
        if Personalidad == "Roja":
            print("Tu personalidad " + Personalidad + " es una personalidad que se caracteriza por: Ser Directo, estar orientado a resultados, ser decisivo, ver la vida como una misión, no concibes perder el tiempo.")
        elif Personalidad == "Azul":
            print("Tu personalidad " + Personalidad + " es una personalidad que se caracteriza por: Ser precisó, analítico i estructurad, tomar desiciones basadas en datos, no dar un paso sin tenerlo todo claro, valorar el orden y la calidad por encima de la cantidad.")
        elif Personalidad == "Amarilla":
            print("Tu personalidad " + Personalidad + " es una personalidad que se caracteriza por: Ser entusiasta, optimista y creativo, disfrutar del presente, conectar fàcilmente con las personas,contagiar energía y preferir la espontaneidadantes que el orden.")
        elif Personalidad == "Verde":
            print("Tu personalidad " + Personalidad + " es una personalidad que se caracteriza por: Ser tranquilo, paciente y leal, buscal la armonía y el equilibrio, mantener unido al equipo, escuchar más de lo que hablas y evitar los conflictossiempre que sea posible.")
        else:
            print("No se pudo determinar tu personalidad.")
    else:
        print("Test cancelado.")
        print("nos vemos pronto " + nombre + "!")
else: 
    print("Codigo de confirmación incorrecto.") 
    print ("Por favor, inténtelo de nuevo.")
    Confirmacion = int(input("Ingrese el codigo de confirmación enviado a su correo: "))
    if Confirmacion == confirmacion_numero:
        print("Codigo de confirmación correcto. ¡Bienvenido, " + nombre + "!")
    else: 
        print("Codigo de confirmación incorrecto.")
        print ("se le ha bloqueado el acceso a su cuenta por seguridad.")