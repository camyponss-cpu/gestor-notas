def evaluar_respuesta():

    respuesta = input("Tienes sueño? (y/N): ").lower()
    
    afirmativas = ['y', 'yes', 's', 'sí', 'si']
    negativas = ['n', 'no']
    
    if respuesta in afirmativas:
        return True
    elif respuesta in negativas:
        return False
    else:
        return False

tiene_sueño = evaluar_respuesta()

if tiene_sueño:
    print("Ve a dormir un rato.")
else:
    print("¡Excelente! A seguir trabajando.")