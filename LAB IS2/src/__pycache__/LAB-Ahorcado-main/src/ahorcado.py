from csv import reader
import random

def cargar_palabras(ruta):
    ''' 
    Recibe la ruta de un fichero de texto que contiene una palabra por línea y devuelve
    dichas palabras en una lista.    
    
    :param ruta: Ruta de un fichero de texto. El fichero debe contener una palabra por línea.
    :type ruta: str
    :return: Una lista con las palabras leías del fichero
    :rtype: list[str]
    '''
    
    with open(ruta, encoding='utf-8') as f:
        res = []
        for linea in f:
            res.append(linea.strip()) # strip() elimina los espacios en blanco y saltos de línea al principio y al final
        return res

def elegir_palabra(palabras):
    '''
    Elige la palabra a adivinar:
    - Selecciona una palabra aleatoria de la lista 'palabras'
    - Devuelve la palabra seleccionada
    Ayuda: 
    - La función 'random.choice' del paquete 'random' recibe una lista de opciones y 
      devuelve una de ellas seleccionada aleatoriamente.

    :param palabras: Lista con las palabras a seleccionar
    :type palabras: list[str]
    :return: La palabra seleccionada
    :rtype: str
    '''
    palabra_aleatoria= random.choice(palabras)
    return palabra_aleatoria
def enmascarar_palabra(palabra, letras_probadas):
    '''
    Enmascarar la palabra:
    - Inicializar una lista vacía. 
    - Recorrer cada letra de la palabra, añadiendola a la cadena resultado 
      si forma parte de las letras_probadas, o añadiendo un '_' en caso contrario. 
    - Devuelve una cadena con la palabra enmascarada.
    
    :param palabra: Palabra que se quiere enmascarar
    :type palabra: str
    :param letras_probadas: Conjunto con las letras que ya se han probado
    :type letras_probadas: set[str]
    :return: La palabra original en la que las letras que no se han probado
       aparecen enmascaradas con un _.
    :rtype: str
    '''
    res=[]
    for letra in palabra :
        if  letra  in letras_probadas:
            res.append(letra)
        else:
            res.append('_')
    return res

def mensaje_error(letras_probadas,letra):
    if len(letra)!=1:
        print("Solo puedes introducir una letra. ")
    elif not letra.isalpha():
        print("Debes introducir un carácter alfabético. ")
    elif  letra in letras_probadas:
        print("Ya has introducido esa letra antes. ")


def letra_valida(letras_probadas, letra):
    if letra.isalpha()and len(letra)==1 and letra not in letras_probadas:
        return True
    else:
        return False


def pedir_letra(letras_probadas):
    '''
    Pedir la siguiente letra:
    - Pedirle al usuario que escriba la siguiente letra por teclado
    - Comprobar si la letra indicada es válida (tiene un solo caracter, es un caracter alfabético y no es una de las letras ya introducidas)
    - Mientras que la letra introducida no sea una letra válida, mostrar un mensaje de error y volver a pedir la letra
    - Considerar las letras en minúsculas aunque el usuario las escriba en mayúsculas
    - Devolver la letra
    Ayuda:
    - La función 'input' permite leer una cadena de texto desde la entrada estándar
    - El método 'lower' aplicado a una cadena devuelve una copia de la cadena en minúsculas
    - Defina dos funciones auxiliares:
        * letra_valida, que dado el conjunto de letras probadas y la letra introducida,
          devuelve True si la letra es válida, y False en caso contrario.
        * mensaje_error, que dados el conjunto de letras probads y una letra, devuelve un mensaje de error indicando,
          el motivo por el que la letra no es válida. Los mensajes de error deben ser:
               -  "Solo puedes introducir una letra. ", no tiene exactamente un caracter.
               -  "Debes introducir un carácter alfabético. ", si no introduce una letra.
               -  "Ya has introducido esa letra antes. ", si el problema es que ya introdujo esa letra.
    else:
        msg = "Ya has introducido esa letra antes. "
    :param letras_probadas: Conjunto con las letras que ya se han probado
    :type letras_probadas: set[str]
    :return: La letra que el usuario quiere probar
    :rtype: str
    '''
    letra = input("Introduzca la letra por favor: ").lower()
    while not letra_valida(letras_probadas,letra): 
        mensaje_error(letras_probadas,letra)
        letra=input("Introduzca la letra porfavor: ").lower()
    else:
            return letra



def mostrar_mensaje(acierto:bool):
        
    if acierto:
        print("¡Bien hecho! Esa letra está en la palabra.")
    else:
        print("Lo siento, esa letra no está en la palabra.")
    
def comprobar_letra(palabra_secreta, letra):
    result= letra in palabra_secreta
    mostrar_mensaje(result)
    return result

def comprobar_palabra_completa(palabra_secreta, letras_probadas):
    result= True
    for letra_secreta in palabra_secreta:
        if not letra_secreta in letras_probadas:
            result=False
            break
    return result
def ejecutar_turno(palabra_secreta, letras_probadas):
    enmascarada= enmascarar_palabra(palabra_secreta, letras_probadas)
    print(f"Palabra: {enmascarada}")
    print(f"Letras probadas: {letras_probadas}")
    letra = pedir_letra(letras_probadas)
    letras_probadas.add(letra)
    return comprobar_letra(palabra_secreta, letra)

def jugar(max_intentos, palabras):
    print("Bienvenido al ahorcadoFP")
    palabra_secreta=elegir_palabra(palabras)
    letras_probadas,intentos_fallidos=[],0
    intentos_restantes= max_intentos-intentos_fallidos
    while intentos_fallidos < max_intentos and not comprobar_palabra_completa(palabra_secreta,letras_probadas):
        acierto= ejecutar_turno(palabra_secreta,letras_probadas)
        if not acierto:
            intentos_fallidos +=1
            intentos_restantes=max_intentos-intentos_fallidos
        if comprobar_palabra_completa(palabra_secreta,letras_probadas):
            print("Has ganao el juego")
        else:
            print("Te quedan", intentos_restantes)
    pass