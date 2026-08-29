def fibonacci_menores_que(limite):
    serie = [0, 1]
    
    if limite <= 0:
        return []
    elif limite == 1:
        return [0]
    
    while True:
        siguiente = serie[-1] + serie[-2]
        
        if siguiente >= limite:
            break
            
        serie.append(siguiente)
        
    return serie

numero_usuario = int(input("Introduce un número: "))

resultado = fibonacci_menores_que(numero_usuario)

print(f"\nLos números de fibonacci desde el 0 hasta el {numero_usuario} son:")
print(resultado)
