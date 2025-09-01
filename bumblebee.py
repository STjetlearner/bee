import pgzrun
import random

WIDTH = 500
HEIGHT = 300

bee = Actor("bee")
flower = Actor("flower")
flower.pos = (250, 150)  # start in center

def draw():
    screen.blit("background", (0, 0))
    bee.draw()
    flower.draw()

def move():
    flower.x = random.randint(0, WIDTH - flower.width)
    flower.y = random.randint(0, HEIGHT - flower.height)

def update():
    if keyboard.left:
        bee.x -= 10
    elif keyboard.right:
        bee.x += 10
    elif keyboard.up:
        bee.y -= 10
    elif keyboard.down:
        bee.y += 10

    if bee.inflate(-100000000, -1000000000).colliderect(flower):
        move()

pgzrun.go()