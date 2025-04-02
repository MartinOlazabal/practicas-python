import random
from art import logo
print(logo)
print(f'Welcome to Black Jack game!\n')

# Creditos iniciales del usuario
initial_credits = 1000
# Inicializacion de la variable apuesta
player_bet = 0
# Primeras cartas de la mano
card_player_counter = 0
card_dealer_counter = 0
# Lista de cartas posibles en el juego
cards = [11, 2, 3, 4, 5, 6, 7, 8, 9, 10, 10, 10, 10]
# Lista de posibles combinaciones de apuestas
possibles_bets = [50,100,250,500,inicial_credits]



def bet_summ(amount):
    if amount - 50 >= 0:
        print(f'Bets: {possibles_bets}')
        bet = input('Choose your bet: ')
        # Asegura un caso de error de tipeo
        if (
                bet != str(possibles_bets[0])
                and bet != str(possibles_bets[1])
                and bet != str(possibles_bets[2])
                and bet != str(possibles_bets[3])
                and bet != str(possibles_bets[4])
        ):
            print('Incorrect Value')
            return bet_summ(amount)
        else:
            bet_pot = int(bet)
            # Pregunta si tiene suficiente dinero para la apuesta determinada
            if amount - bet_pot < 0:
                print('You dont have enough credits, choose other bet.\n')
                return bet_summ(amount)
            else:
                amount -= bet_pot
                print(f'Your bet: {bet_pot}\nCredits: {amount}\n')
                finish_bet = input('Deal/Bet ').lower()
                print('\n'*2)
                if finish_bet == 'bet':
                    return bet_summ(amount)
                elif finish_bet == 'deal':
                    return int(amount)
                elif finish_bet != 'bet' and finish_bet != 'deal':
                    print('Incorrect Value.')
                    amount += bet_pot
                    return bet_summ(amount)
    else:
        amount = 0
        return amount
        

def hand_trigger():
    card_1_user = random.choice(cards)
    card_2_user = random.choice(cards)
    card_1_machine = random.choice(cards)
    card_2_machine = random.choice(cards)
    total_user = card_1_user + card_2_user
    all_cards_cpu = [card_1_machine,card_2_machine]
    all_cards_user = [card_1_user,card_2_user]
    # Muestra la carta al Usurario
    print(f'Your Cards: "{all_cards_user}"\nTotal: {total_user}')
    print('\n')
    # Muestra las cartas de la maquina
    total_machine = card_1_machine + card_2_machine
    print(f'CPU: "{card_1_machine}" && "**"','\n'*2)
    stand = False

    # Comienza a Jugar el usuario
    while total_user < 21 and not stand:
        deal = input('Hit or Stand \n').lower()
        if deal == 'hit':
            extra_card_user = random.choice(cards)
            total_user += extra_card_user
            all_cards_user.append(extra_card_user)
            print(f'Extra Card: {extra_card_user}\nTotal: {total_user}')
            print(f'Your cards: {all_cards_user}\n')
        elif deal == 'stand':
            print('You Stand!\n')
            stand = True
    if total_user > 21:
        print(f'CPU cards: {all_cards_cpu}\nTotal: {total_machine}\n')
        print('You Lose :/ \n')
        return 0
    else:

    # Comienza a jugar la maquina
        while total_machine < 17:
            extra_card = random.choice(cards)
            total_machine += extra_card
            all_cards_cpu.append(extra_card)
            print(f'Cpu cards: {all_cards_cpu}\nTotal: {total_machine}')
        # Decide quien gana
        if total_machine > 21:
            print('You Win!!!\n')
            return True
        else:
            if total_machine < total_user:
                print(f'CPU cards: "{all_cards_cpu}"\nTotal: {total_machine}\n')
                print('You Win!!!\n')
                return 1
            elif total_machine == total_user:
                print('Draw\n')
                print(f'CPU cards: "{all_cards_cpu}"\nTotal: {total_machine}\n')
                return 2
            elif total_machine > total_user:
                print(f'CPU cards: "{all_cards_cpu}"\nTotal: {total_machine}\n')
                print('You Lose :/ \n')
                return 0


def finish_game(user_credit):
    if user_credit - 50 < 0:
        return True
    else:
        other_hand = input('Continue PLaying or withdraw: "C" "W"').lower()
        if other_hand == 'w':
            print('See your the next time! :) ')
            return True
        elif other_hand == 'c':
            return False
        else:
            finish_game(user_credit)



def start_game(player_cash):
    end_game = False
    start = input('Star Game? Y/N ').lower()
    if start == 'y' or  start == 'yes':
        print(f'Your Pot: {player_cash}')
    elif start == 'n' or start == 'no':
        print('Come back whenever you want')
        return print('Bye!')
    elif (start != 'y' or start != 'yes') and  (start != 'n' or start != 'no'):
        start_game(player_cash)

    if start == 'y' or 'yes':
       end_game = False
       while not end_game:
            user_credit = bet_summ(player_cash)
            result = hand_trigger()
            dif_credits = player_cash
            if result == 2:
                print(f'Credits: {player_cash}')
            elif result == 1:
                dif_credits -= user_credit
                user_credit += dif_credits*2
                player_cash = user_credit
                print(f'Credits: {user_credit}')
            elif result == 0 or result == 3:
                player_cash = user_credit
                print(f'Credits: {player_cash}')
            print('Out of Credits.')
            end_game = finish_game(player_cash)




# Activacion de las funciones en conjunto
start_game(initial_credits)









