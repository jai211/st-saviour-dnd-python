import random
import time

from draw import draw_d20, draw_d6, draw_d4

def print_dramatic_text(text: str, delay=0.1):
    for char in text:
        print(char, end='', flush=True)
        time.sleep(delay)
    print()

if __name__ == '__main__':
    # create character by collecting user input (name + class)
    # print character sheet
    # specify roll that must be beat and enemy initiative by collecting user input
    # any buffs / debuffs?
    # any critical success / failure?

    name = input('Name: ')
    animal = input('animal: ')

    print('Your name is ' + name + ' and your animal is ' + animal + '.')
    print_dramatic_text('You are your favorite animal and your job is to get fat for the winter ...')
    print_dramatic_text('As long as you do not eat over 21 pieces of food of course!')
    print_dramatic_text('How many rounds can you survive before getting full?')


    rounds = 0
    score = 0

    while rounds <= 21:
        input('Press Enter to roll a d6.')
        roll = random.randint(1, 6)
        draw_d6(roll)

        if roll == 1:
            #buff for rolling the number 1
            print(' this was so close to perfect symmetry so you eat an extra piece of food')
            score += roll

        if roll > 1:
            print ('man you need to eat more food')
            score += roll
    
        
        if score >= 21:
            print(f'Your score is {score}')
            print_dramatic_text('You lose!')
            break

        print(f'Your score is {score}')
        input ('Press Enter to roll a d20')
        roll = random.randint(1, 20)
        draw_d20(roll)

        if roll == 8:
            score += roll + 2
            #buff for getting having a score of 8
            print('perfect symemtry is twice the fun! You get to eat 2 more pieces')
            print(f'Your score is {score}')

        elif roll > 1:
          score += roll
          print ('you are still hungry keep on eating')
    


        if score == 11:
            score += roll + 10
            # debuff immediate score of 21 penalty
            print_dramatic_text ('You were so close to being symetrical ')
            print(f'Your score is {score}')
            break
        
        if score == 21:
            print(f'Your score is {score}')
            print_dramatic_text('You lose!')
            break

        print(f'Your score is {score}')
        rounds += 1

    print_dramatic_text('you have played the maximum number of rounds!')
    print_dramatic_text('Count how many times you rolled the dice to see your highest score!')
