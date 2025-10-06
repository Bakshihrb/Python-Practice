print('Welcome to  Treasure Island')

print("Your mission is to find the treasure.")

choice1 = input('You\'r  at a crossroad, where do you want to go ? Type "left" or "right".').lower()



if choice1 == 'left':
    choice2 = input('You\'ve came to a lake .'
          ' There is an island in the middle of the lake.'
          ' Type "wait" to wait for the baot.'
          ' Type "Swim" to swim accross ').lower()

    if choice2 == 'wait':
        choice3 = input(" You arrive at the island unharmed. "
              "There is house with 3 doors . One Red , One Blue and One Yellow."
              "Which color do you choose? ").lower()
        if choice3 == 'red':
            print("Its a room full of fire, Game OVER BITCH")
        elif choice3 == 'blue':
            print("Its nuclear attack, Game over")
        elif choice3 == 'yellow':
            print("You have won the game")
        else:
            print("You choose the door which doesnt exist because you think your some smart ass, Game Over")

    else:
        print("You are crushed by elephant")
else:
    print("You fell into a pit, Game Over")
