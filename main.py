#Operate the bee with your arrows keys. Get it to touch the flower. See how many times the bee can do that before one minute
import random
import pgzrun

#dimensions
WIDTH = 400
HEIGHT = 400
TITLE = "Touch the flower!"

#create actors
bee = Actor("bee")
flower = Actor("flower")

bee.pos = 100,75
flower.pos = 200,200

#Score
score = 0
game_over = False

#draw actors and score on screen
def draw():
    #Non-moving actor - use blit
    screen.blit("land",(0,0))

    bee.draw()
    flower.draw()

    screen.draw.text("score = "+str(score), (20,20), fontsize = 30, color = "black")
    
    #At the end of game (one min)
    if game_over:
        screen.fill("light pink")
        screen.draw.text("Time is up! Your final score is "+str(score), midtop = (WIDTH/2, 10), fontsize = 30, color = "black")

#move flower to random positions
def place():
   flower.x = random.randint(20,380)
   flower.y = random.randint(20,380)

#Game
def update():
    global score

    #(0,0) = TOP LEFT of screen; NOT CENTER
    if keyboard.left:
        bee.x = bee.x -2
    if keyboard.right:
        bee.x = bee.x + 2
    if keyboard.up:
        bee.y = bee.y - 2
    if keyboard.down:
        bee.y = bee.y + 2
    
    #Colliderect = collision between TWO ACTORS
    if bee.colliderect(flower):
        score = score + 10
        place()

#Game over
def time_up():
    global game_over
    game_over = True

#Call game over after one min
clock.schedule(time_up, 60.0)

pgzrun.go()