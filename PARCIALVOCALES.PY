vocales = ["A", "E", "I", "O", "U", "a", "e", "i", "o", "u"]
texto = "Hola mundo Mariano Chau"

def eliminar_vocales(vocales:list, texto:str):
    nueva_cadena = ""
    
    for i in range(len(texto)):
        es_vocal = False
        for j in range(len(vocales)):
            if texto[i] == vocales[j]:
                es_vocal = True
                letra = vocales[j] 
                break
            
        ya_aparecio = False
        
        if es_vocal == True:
            ya_aparecio = False
            for k in range(len(nueva_cadena)):
                c = nueva_cadena[k]
                if ord(c) >= 65 and ord(c) <= 90:
                    c = chr(ord(c) + 32)
                if c == letra:
                    ya_aparecio = True
                    break

        if ya_aparecio == False:
            nueva_cadena += texto[i] 

    return nueva_cadena

resultado = eliminar_vocales(vocales, texto)
print(resultado)  
