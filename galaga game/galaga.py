import pgzrun

TITLE="Galaga-shoot the aliens!"
aliens=[]
WIDTH=600
HEIGHT=600
ship=Actor("spaceship.png")
ship.x=300
ship.y=500
for i in range(3):
    for j in range (4):
        aliena=Actor("alien.png")
        aliena.x=100+i*100
        aliena.y=100+j*50
        aliens.append(aliena)


score=0
def draw():
    screen.clear()
    screen.fill("black")
    ship.draw()
    for i in aliens:
        i.draw()
def update():
    pass

pgzrun.go()     