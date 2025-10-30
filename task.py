import random
rock = '''
    _______
---'   ____)
      (_____)
      (_____)
      (____)
---.__(___)
'''

paper = '''
    _______
---'   ____)____
          ______)
          _______)
         _______)
---.__________)
'''

scissors = '''
    _______
---'   ____)____
          ______)
       __________)
      (____)
---.__(___)
'''

print("Lets play a game")
user_input = int(input('What did you choose? Type 0 for Rock, 1 for paper or 2 for scissors: \n'))

# Computer Algorithm

random_number = random.randint(1, 9)
choice = ''
if random_number <= 3:
    choice = rock
elif random_number > 3 and random_number <= 6:
    choice = paper
else:
    choice = scissors
print(f'Computer choose: \n {choice}')


#User process
choice = ''
if user_input == 0 or user_input == 1 or user_input == 2:
    if user_input == 0:
        choice = rock
    elif user_input == 1:
        choice = paper
    elif user_input == 2:
        choice = scissors
else:
    print("You didn't choose a valid number")

print(f'You choose: \n {choice}')

#Winning Algorithm
algorithm = ''
if choice == rock and choice == scissors:
    choice = rock
elif choice == scissors and choice == paper:
    choice = scissors
elif choice == paper and choice == rock:
    choice = rock

#Decision Algorithm

print(f'{} {choice} wins')