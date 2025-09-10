
'''
numero = int(input("Digite um número: "))

if numero > 0:
    print("Esse número é positivo")
else:
    print("Esse número é negativo.")

numero2 = int(input("Digite um número "))

if numero2 > 10:
    print("Verdadeiro")
else:
    print("Falso")
    
idade = int(input("Qual a sua idade? "))
    
if idade >= 18:
    print("Você é de maior")
else:
    print("Você é de menor")

senha = (str(input("Senha: ")))

if senha == "bananadepijamab1b2":
    print("Senha correta!")
else:
    print("Sua senha está incorreta")
    
N1 = (int(input("Qual o primeiro número? ")))
N2 = (int(input("Qual o segundo número? ")))

if N1 > N2:
    print("O primeiro número é maior")
else:
    print("O segundo número é maior")
    
N1 = (int(input("Qual o primeiro número? ")))
N2 = (int(input("Qual o segundo número? ")))
N3 = (int(input("Qual o terceiro número? ")))

if N1 > N2 and N1 > N3:
    print("O primeiro número é maior")
elif N2 > N1 and N2 > N3:
    print("O segundo número é maior")
else:
    print("O terceiro número é maior")

nota = (float(input("Qual a sua nota? ")))

if nota >= 7:
    print("Você está aprovado!")
else:
    print("Você está reprovado")
    
idadec1 = int((input("Primeiro classificado ")))
idadec2 = int((input("segundo classificado ")))
idadec3 = int((input("terceiro classificado ")))

if idadec1 > idadec2 and idadec1 > idadec3:
    print("Por ordem de idade, o primeiro classificado foi escolhido")
elif idadec2 > idadec1 and idadec2 > idadec3:
    print("Por ordem de idade, o segundo classificado foi escolhido")
else:
    print("Por ordem de idade, o terceiro classificado foi escolhido")

temperatura = (int(input("Qual é a temperatura atual? ")))

if temperatura > 0:
    print("Quente")
else:
    print("Frio")

turno = int(input("Qual o turno em que você estuda Python? "))

if turno >= 6 and turno <= 11:
    print("Manhã")
elif turno >= 12 and turno <= 18:
    print("Tarde")
elif turno >= 19 and turno <= 23:
    print("noite")
else:
    print("Madrugada")
    
velocidade = (int(input("Qual velocidade você passou no radar de 50km/h? ")))

if velocidade <= 50:
    print("Você não levou multa")
else:
    print("Pode preparar o bolso")
    
num = int(input("Digite um número de 1 a 100"))
if num <= 0 and num >= 101:
    print("Não seguiu os termos requisitados")
else:
    print("Você selecionou um número entre 1 a 100")

soma = int(input("Qual valor multiplicado a ele mesmo equivale ao número exato de 100? "))
if soma == 10:
    print("Esse número traz o valor igual a resposta exigida")
else:
    print("Esse número traz o valor diferente da resposta exigida")
'''

vogais = input("Me informe uma vogal")

if vogais == "aeiou":
    print("Correto!")
else:
    print("Errado, esse número é uma consoante.")

