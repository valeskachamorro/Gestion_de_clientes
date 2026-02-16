import re # se importa re que ayuda a regular las expresiones, en este caso nos ayuda en el email

#funcion para validar que el nombre solo pueda ser texto (contener letras)
def validar_nombre_apellido(texto):
    return texto.isalpha()   #.isalpha nos ayuda a identificar que solo ingresaron letras entrega true o false cuando se ingresa otro caracter
#funcion para validar que el telefono solo pueda ser numeros
def validar_telefono(telefono):
    return telefono.isdigit()  #.isdigit nos ayuda a identificar si el caracter ingresado es un numero entrega true o false si ingresan otros caracteres
#funcion para validar email
def validar_email(email):

    patron = r'^[\w\.-]+@[\w\.-]+\.\w+$'    #esto indica el "patron" como se debe ver el email: antes del @ puede contener letras, numeros, puntos o guiones, despues del @ debe ir el dominio, un punto y la extencion que corresponda(.cl, .com, etc)
    return re.match(patron, email) is not None  # match compara el dato ingresado con el patron