from turtle import *

def window(bg):
    Screen()
    title("Effet phi")
    bgcolor(bg)
    speed(0)
    ht()
color("black")

def drawCross(size):
    """dessine la croix au centre de l'affichage"""
    penup()
    home()
    pendown()
    pensize(5)
    fd(int(size))
    fd(-2*int(size))
    fd(int(size))
    rt(90)
    fd(int(size))
    fd(-2*int(size))
    pensize(1)

def drawCircle(size):
    """dessine tout les cercles qui sont autour de la croix"""
    penup()
    goto(75,275)
    for i in range(12):
        penup()
        rt(30)
        fd(150)
        pendown()
        color("#f73af7")
        begin_fill()
        circle(size)
        end_fill()

def blinking(size):
    """dessine les cercles avec la couleur du fond pour les faires disparaitre un à un 
    dans le but de simuler un effet de clignotement"""
    penup()
    goto(75,275)
    while True:
        penup()
        rt(30)
        fd(150)
        pendown()
        color("#bbb2b2")
        begin_fill()
        circle(size)
        end_fill()
        color("#f73af7")
        begin_fill()
        circle(size)
        end_fill()

window('#bbb2b2')
drawCross(25)
home()
drawCircle(25)
blinking(25)
