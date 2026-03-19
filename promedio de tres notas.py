#Este codigo fue desarrollado por el estudiante: Roberh Fernando Fernandez Llori
#Tarea:Funciones con parámetros y retorno de valores.
#Problema elegido: Promedio de tres notas ingresadas por el usuario.
def promedio_notas(nota1, nota2, nota3):
    Promedio = (nota1 + nota2 + nota3)/3
    return Promedio
def main():
    n1 = float(input("Ingrese la primera nota:"))
    n2 = float(input("Ingrese la segunda nota:"))
    n3 = float(input("Ingrese la tercera nota:"))
    
    Resultado = promedio_notas(n1, n2, n3)
    print(f"El promedio de las tres notas es: {Resultado}")
main()