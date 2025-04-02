import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q', 'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '(', ')', '*', '+']

print("Welcome to the PyPassword Generator!")
nr_letters = int(input("How many letters would you like in your password?\n"))
nr_symbols = int(input(f"How many symbols would you like?\n"))
nr_numbers = int(input(f"How many numbers would you like?\n"))

final_password = ''

#Easy Version
# for number in range(0,nr_letters):
#     aux = letters[random.randint(0,25)]
#     final_password += aux
#
# for number in range(0,nr_symbols):
#     aux = symbols[random.randint(0,7)]
#     final_password += aux
#
# for number in range(0,nr_numbers):
#     aux = numbers[random.randint(0,8)]
#     final_password += aux



# Hard Version
aux_list = []

for number in range(0,nr_letters):
    aux = letters[random.randint(0,25)]
    aux_list.append(aux)

for number in range(0,nr_symbols):
    aux = symbols[random.randint(0,7)]
    aux_list.append(aux)

for number in range(0,nr_numbers):
    aux = numbers[random.randint(0,8)]
    aux_list.append(aux)

random.shuffle(aux_list)
final_password = ''.join(aux_list)
print('Your password is: ', final_password)
