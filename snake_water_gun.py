import random
emoji = {
    "s": "\U0001F40D",
    "w": "\U0001F4A7",
    "g": "\U0001F52B"
}

def game_win(user, computer):
    if user == computer:
        return None

    if user == "s" and computer == "w":
        return True
    if user == "w" and computer == "s":
        return False
    

    if user == "w" and computer == "g":
        return True
    if user == "g" and computer == "w":
        return False
    
    
    if user == "g" and computer == "s":
        return True
    if user == "s" and computer == "g":
        return False


random_no = random.randint(1,3)

print('Computer turn: Waater(w), Snake(s), Gun(g) ')

if random_no == 1:
    computer = "s"
if random_no == 2:
    computer = "w"
else:
    computer = "g"        

user = input ( 'Your turn: water(w), snake(s), Gun(g) ').lower()

result = game_win(user,computer)

print(f"\n you choose: {emoji[user]}({user})")
print(f"\n computer choose: {emoji[computer]}({computer})")

if result is None:
    print("It's a draw!")

elif(result):
    print("You win!\U0001F601")
else:
    print("You lose!\U0001F61E")       


