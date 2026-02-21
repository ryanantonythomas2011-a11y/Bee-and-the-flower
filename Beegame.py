import pgzrun
import random

WIDTH=1000
HEIGHT=1000

score=0
Game_Over=False
Bee=Actor("bee")
Bee.pos=100,100
Flower=Actor("flower")
Flower.pos=300,300
def draw():
    '''screen.blit("garden",(0,0))'''
    screen.fill((0,255,0))
    Flower.draw()
    Bee.draw()
    screen.draw.text("score:"+str(score),color=(20,30,50),center=(40,20))
def change_flower():
    Flower.x=random.randint(50,950)
    Flower.y=random.randint(50,950)
def timer():
    global Game_Over
    Game_Over=True
def update():
    global score
    if keyboard.left:
        Bee.x=Bee.x-2
    elif keyboard.right:
        Bee.x=Bee.x+2
    elif keyboard.up:
        Bee.y=Bee.y-2
    elif keyboard.down:
        Bee.y=Bee.y+2
    Flower_collected=Bee.colliderect(Flower)
    if Flower_collected:
        score+=10
        change_flower()

clock.schedule(timer,60)
















pgzrun.go()


