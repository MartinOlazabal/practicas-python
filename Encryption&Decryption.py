from art import  logo

# Declaracion de Variables 
alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
numbers_list = ['0','1','2','3','4','5','6','7','8','9']
special_characters = [' ', '!', '"', '#', '$', '%', '&', "'", '(', ')', '*', '+', ',', '-', '.', '/', ':', ';', '<', '=', '>', '?', '@', '[',']', '^', '_', '', '{', '|', '}', '~']

restart = 'yes'
# Comienza el programa hasta que no se quiera encriptar nada mas
while restart.lower() == 'yes':

    def caesar(original_text, shift_amount, encode_or_decode):
        output_text = ""
        if encode_or_decode == "decode":
            shift_amount *= -1
        for letter in original_text:
            if letter in alphabet:
                shifted_position = alphabet.index(letter) + shift_amount
                shifted_position %= len(alphabet)
                output_text += alphabet[shifted_position]
            elif letter in numbers_list:
                shifted_position = numbers_list.index(letter) + shift_amount
                shifted_position %= len(numbers_list)
                output_text += numbers_list[shifted_position]
            elif letter in special_characters:
                shifted_position = special_characters.index(letter) + shift_amount
                shifted_position %= len(special_characters)
                output_text += special_characters[shifted_position]
            else:
                output_text += letter
        print(f"Here is the {encode_or_decode}d result: {output_text}")


    
    print(logo)
    # Pregunta si quiero encriptar o descencriptar el texto
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))



    caesar(original_text=text, shift_amount=shift, encode_or_decode=direction)
    restart = input("Type 'yes' if you want to go again. Otherwise, type 'no'")
