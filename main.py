# TODO-1: Ask the user for input
# TODO-2: Save data into dictionary {name: price}
# TODO-3: Whether if new bids need to be added
# TODO-4: Compare bids in dictionary

auction = {}


aux = 0
flag = True

while flag:
    user_name = input("Write your name: \n")
    user_bid = int(input("Tip your bid"))
    auction[aux] = [user_name,user_bid]
    aux += 1
    final_bid =  input("There are someone else for bidding? type 'yes' or 'no'").lower()
    # Loop for misspelled words
    while final_bid != 'yes' and  final_bid != 'no':
        final_bid = input("type 'yes' or 'no'").lower()

    if final_bid == 'no':
        flag = False
    else:
        print("\n" * 20)

highest_bid = auction[0][1]
index = 0
for key in auction:
    if auction[key][1] > highest_bid:
        index = key
        highest_bid = auction[key][1]

print(f'Highest bid:\nName: {auction[index][0].title()}\nbid:  {highest_bid}')



