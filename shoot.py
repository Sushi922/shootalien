import pgzrun
from random import randint

WIDTH=500
HEIGHT=500                 
TITLE="Alien game"

message=""

hi=Actor("hi.jpg")

def draw():

    screen.clear()
    screen.fill("pink")
    hi.draw()

    screen.draw.text(message,center=(250,10),fontsize=30)                                             

def placecharacter():
    hi.x=randint(20,480)
    hi.y=randint(20,480)

def on_mouse_down(pos):
    global message
    if hi.collidepoint(pos):
        message="Good Shot"
        placecharacter()
    else:
        message="You Missed"


pgzrun.go()