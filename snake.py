

"""
v02 : pareil mais au moins on peut sortir du programme
avec la touche 'q', ou avec la souris en fermant la fenêtre
"""

from random import randint
import pygame as pg

pg.init()
screen = pg.display.set_mode((400, 400))
clock = pg.time.Clock()
# les coordonnées du corps du serpent
snake = [(10, 15),(11, 15),(12, 15),]
direction = (1, 0)
fruit=(10,10)
def drawsnake(snake):
    for segment in snake:
        x, y = segment
        rect=pg.Rect(x*20,y*20,20,20)
        pg.draw.rect(screen,(255,0,0),rect)
    return
def movesnake(snake,direction):
        head_x,head_y=snake[-1]
        dir_x,dir_y=direction
        new_head=(head_x+dir_x,head_y+dir_y)
        snake.append(new_head)
        snake.pop(0)
        return(snake)

def drawfruit(fruit):
    x,y=fruit
    rect pg.Rect(x*20,y*20,20,20)
    pg.draw.rect(screen,(0,255,0),rect)
    return

def gameover(snake):
    if snake[-1] in snake[:-1]:
        f
# on rajoute une condition à la boucle: si on la passe à False le programme s'arrête
running = True
while running:

    clock.tick(1)

    # on itère sur tous les évênements qui ont eu lieu depuis le précédent appel
    # ici donc tous les évènements survenus durant la seconde précédente
    for event in pg.event.get():
        # chaque évênement à un type qui décrit la nature de l'évênement
        # un type de pg.QUIT signifie que l'on a cliqué sur la "croix" de la fenêtre
        if event.type == pg.QUIT:
            running = False
        # un type de pg.KEYDOWN signifie que l'on a appuyé une touche du clavier
        elif event.type == pg.KEYDOWN:
            # si la touche est "Q" on veut quitter le programme
            if event.key == pg.K_q:
                running = False
            elif event.key==pg.K_UP:
                direction=(0,-1)
            elif event.key==pg.K_DOWN:
                direction=(0,1)
            elif event.key==pg.K_LEFT:
                direction=(-1,0)
            elif event.key==pg.K_RIGHT:
                direction=(1,0)

    # xxx ici c'est discutable, car si on tape 'q'
    # on va quand même changer de couleur avant de sortir...

    #random_color = (randint(0, 255), randint(0, 255), randint(0, 255))
    #screen.fill(random_color)
    pg.display.update()



    screen.fill((0,0,0))
    width,height=20,20
    for k in range(30):
        for i in range(30):
            x,y=20*k,20*i
            rect = pg.Rect(x,y,width,height)
            if (k+i)%2==0:
                colour=(0,0,0)
            else:
                colour=(255,255,255)
            pg.draw.rect(screen,colour,rect)

    drawsnake(snake)
    movesnake(snake,direction)
    drawfruit(fruit)


    
pg.display.update()


# Enfin on rajoute un appel à pg.quit()
# Cet appel va permettre à Pygame de "bien s'éteindre" et éviter des bugs sous Windows
pg.quit()