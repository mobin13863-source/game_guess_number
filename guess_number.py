from random import randint


def welcome():

    '''
    return a rules game for use
    '''

    print('the rurles is this')
    print()
    print('welcome to my funny game')
    print('this game is abuet a a stay a number and')
    print('you shoud guess that number')
    print('and a tell you my number is larger or less')
    print("but you shoud guess number 1 betwen 20 ")
    print('if write 21 my code gets a error and')
    print('you shoud restart at first')
    print()
    print('good luck')
    print()



def win(pc, guess):
    '''
    return True if pc == guess
    '''
    return pc == guess



def get_a_number():

    '''
    this function is importent, if number of use is int well.. continwe but when number of user is wrong tell some think
    '''

    while True:
        try: #this is a new for test, (try) say mybe in this function has Error
            res = int(input('what is your number: '))
            if 1 <= res <= 20:
                return res
            else:
                print('Error... please fallow the rules')
        except ValueError: # if we have Error use this line and that type of Error
            print('pleas Choose carefully...')


def answer(pc, guess):
    '''
    return the answer computer
    '''
    if pc > guess:
        return "my number is larg... Increase the number"
    if pc < guess:
        return " my number is less... Step back the number"
    else:
        return "well done! you won"



def finesh(number, count):
    '''
    if game is over print somethink and return a computer number and have many user can find number
    and in last aks the user play agein , if prtin y, yes, are (i use a upper() case) one more game 
    is restart and the user can play it
    '''

    print("good game")
    print()
    print(f'my number is {number} and you can guess it in {count} time')
    print()

    answer = input("Do you want play agein? (Y/N)")
    if answer.upper() in ["Y", "ARE", "YAS"]:
        return True
    else:
        return False

def tedad(pc, guess, attempds):
    '''
    return if user guess the number under 5 print somethink
    '''

    if win(pc, guess) and attempds < 5:
        return "well done you guess it in 5 time"
    
welcome()


continue_game = True
while continue_game:

    
    pc = randint(1, 20)

    guess = 0
    count = 0
    jam = 0
    attemps = 0

    

    while not win(pc, guess):
        guess =get_a_number()
        jam += guess
        count += 1
        attemps +=1
        under_5 = tedad (pc, guess, attemps)
        print(answer(pc, guess))

        if under_5:
            print(under_5)
        

    continue_game=finesh(pc, count)
    print(f'and total of your number guess is {jam}')

            