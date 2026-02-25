import random

print('JOGO DA ADIVINHAÇÃO')
lower = 1
high = 100
numRight = random.randint(lower,high)
cont = 1


while True:
    try:
        level = int(input('Escolha um nível de dificuldade\n1-Fácil 2- Médio 3-Difícil'))
    except ValueError:
        print('Opção inválida!')
        continue
    if level > 3:
        print('Escolha uma das opções')
    elif level == 2:
        high *= 5
        print('Nivel médio selecionado')
        break
    elif level == 3:
        high *= 10
        print('Nivel dificil selecionado')
        break
    else:
        print('Nível fácil selecionado!')
        break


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