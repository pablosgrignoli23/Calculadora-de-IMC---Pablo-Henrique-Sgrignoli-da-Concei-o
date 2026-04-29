#Prova: Calculadora de IMC

print('Calculadora de IMC')
peso = float(input('Digite o seu peso (Ex:65.5): '))
altura = float(input('Digite a sua altura (Ex:1.70): '))

IMC = peso/ (altura ** 2)

print(f'\nSeu IMC é: {IMC:.2F}')

if IMC < 18.5:
    print('Você está abaixo do peso!')
elif 18.5 <= IMC <=24.9:
    print('Você está no peso ideal!')
elif 25 <= IMC <=29.9:
    print('Você esta acima do peso!')
elif 30 <= IMC <=34.9:
    print('Você esta em Obesidade grau I!')
elif 35 <= IMC <=39.9:
    print('Você esta em Obesidade grau II!')
else:
    print('Você está em Obesidade grau III')

#Pablo Henrique Sgrignoli da Conceição