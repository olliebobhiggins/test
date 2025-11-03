import pgzrun
from pgzero.actor import Actor
import random
from random import randint

#Size
HEIGHT = 600
WIDTH = 800

#Setting up characters
alien = Actor('alien', (200, 400))
apple2 = Actor('apple2')
box_coin = Actor('box_coin',(400, 300))
greyrectangle = Actor("greyrectangle", (100, 100))

#Controls
show_shop = False
show_instructions = False
def controls():
    global show_instructions
    if keyboard.a:
        alien.x -= 5
    if keyboard.d:
        alien.x += 5
    if keyboard.w:
        alien.y -= 5
    if keyboard.s:
        alien.y += 5
    if keyboard.e:
        random_coins()  
    if keyboard.q:
        show_instructions = True
    else:
        show_instructions = False
    if keyboard.f:
        show_shop == True

#Draw
def draw():
    global show_instructions
    screen.fill('azure')
    alien.draw()
    box_coin.draw()
    apple2.draw()
    greyrectangle.draw()
    screen.draw.text(str(coin_score), (10, 10), color='green')
    if show_instructions:
        screen.draw.text("WASD to move. E to respawn the coin.", (250, 100), color='grey')

#Random coins
coin_score = 0
coins = False
def random_coins():
    global coins
    randintx = randint(325, 475)
    randinty = randint(225, 375)
    apple2.x = randintx
    apple2.y = randinty

#Update
def update():
    global coin_score, coins
    controls()
    
    # Check if we need a new coin at start
    if coins == False:
        random_coins()
    
    # Check collision with the coin
    if alien.colliderect(apple2):
        coin_score += 1
        coins = False  # This triggers the coin to respawn next frame
        apple2.pos = (-100, -100)

    # Check if the shop is open
    if show_shop == True:
        greyrectangle.pos = (400, 300)
    else:
        greyrectangle.pos = (-100, -100)

#Testing
testing = False #Turn testing on/off
if testing == True:
    screen.draw.rect(alien.rect, 'red')

#Run the game
pgzrun.go() 