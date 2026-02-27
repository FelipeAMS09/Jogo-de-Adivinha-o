import random

print('JOGO DA ADIVINHAÇÃO')
lower = 1
high = 100
counter = 1
moves = 0


while True:
    numRight = random.randint(lower,high)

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
            print(f"Tentativas: {counter} ")       
            break
        else:
            if playerNumber > numRight:
                print('Muito Alto!!')
            elif playerNumber < numRight:
                print('Muito Baixo!')
            counter += 1

        if counter == 9:
            print('Suas chances acabaram!!')
            break
        
        if counter == 4:
            if numRight % 2 == 0:
                print('Dica: O número é par')
            elif numRight % 2 == 1:
                print('Dica: O número é ímpar')

    cond = input('Deseja continuar? ').lower
    counter = 1
    if cond == 'nao':
        break