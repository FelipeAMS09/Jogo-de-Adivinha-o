import random

print('JOGO DA ADIVINHAÇÃO')
lower = 1
high = 100
numRight = random.randint(lower,high)
cont = 1
while True:
    try:
        playerNumber = int(input('Digite um número: '))
    except ValueError:
        print('Você não digitou um número')
        continue
        
    if playerNumber == numRight:
        print('Correto')
        print(f"Tentativas: {cont} ")
        break
    else:
        if playerNumber > numRight:
            print('Muito Alto!!')
        elif playerNumber < numRight:
            print('Muito Baixo!')
        cont += 1