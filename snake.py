

"""
v02 : pareil mais au moins on peut sortir du programme
avec la touche 'q', ou avec la souris en fermant la fenêtre
"""

from random import randint
import pygame as pg

pg.init()
screen = pg.display.set_mode((400, 300))
clock = pg.time.Clock()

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
pg.display.update()
