import random

print('JOGO DA ADIVINHAÇÃO\n')
lower = 1
high = 100
counter = 1
moves = 1
wins = 0
lost = 0


while True:
    numRight = random.randint(lower,high)

    while True:
        try:
            level = int(input('Escolha um nível de dificuldade\n1-Fácil 2- Médio 3-Difícil\nNível Escolhido: '))
        except ValueError:
            print('\nOpção inválida!!')
            continue
        if level > 3:
            print('\nEscolha uma das opções!!')
        elif level == 2:
            high *= 5
            print('\nNivel MÉDIO selecionado!')
            break
        elif level == 3:
            high *= 10
            print('\nNivel DIFÍCIL selecionado!')
            break
        else:
            print('\nNível FÁCIL selecionado!')
            break


    while True:

        try:
            playerNumber = int(input('\nDigite um número: '))
        except ValueError:
            print('Você não digitou um número!!')
            continue
            
        if playerNumber == numRight:
            wins += 1
            print('PARABÉNS! Você acertou!!')
            print(f"Você acertou em {counter} tentativas!! ")       
            break
        else:
            if playerNumber > numRight:
                print('Número Muito Alto!!')
            elif playerNumber < numRight:
                print('Número Muito Baixo!')
            counter += 1

        if counter == 9:
            lost += 1
            print('QUE PENA!! Suas chances acabaram!!')
            break
        
        if counter == 4:
            if numRight % 2 == 0:
                print('\nDICA: O número é PAR')
            elif numRight % 2 == 1:
                print('\nDICA: O número é ÍMPAR')
    

    while True:
        
        cond = input('\nDeseja continuar?\n Digite SIM ou NAO: ').lower()
        
        
        if cond == 'nao':
            break
        
        elif cond == 'sim':
            counter = 1
            moves += 1
            break
        else:
            print('Digite apenas SIM ou NAO!!!')
    if cond == 'nao':
        print('\nJOGO ENCERRADO!!')
        if moves > 1:
            print(f'Você jogou {moves} vezes\nVitórias: {wins}\nDerrotas: {lost}')
        else:
            if wins == 0:
                print('Você jogou 1 vez e Perdeu!')
            else:
                print('Você jogou 1 vez e Ganhou!!')
        break
        