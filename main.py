import random

deck = {'1': '1', '2': '2', '3': '3',
        '4': '4', '5': '5', '6': '6',
        '7': '7', '8': '8', '9': '9'}

deck1 = {'1': ' ', '2': ' ', '3': ' ',
        '4': ' ', '5': ' ', '6': ' ',
        '7': ' ', '8': ' ', '9': ' '}

mine_field = random.randint(1, 9)

deck1[f'{mine_field}'] = 'X'

total_count = 0

print('|' +deck['1'] + '|' + deck['2'] + '|' + deck['3'] + '|')
print('+-+-+-+')
print('|' +deck['4'] + '|' + deck['5'] + '|' + deck['6'] + '|')
print('+-+-+-+')
print('|' +deck['7'] + '|' + deck['8'] + '|' + deck['9'] + '|')

while True:
    move = input('В какой клетке безопасно?: ')

    if deck1[f'{move}'] != 'X':
        total_count += 1
        print(f'Вы выйграли! Ваш счет: {total_count}')
    else:
        print(f'Вы взорвались! Ваш счет: {total_count}' )
        break
    
