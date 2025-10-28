from random import randint
import pygame as pg

pg.init()

L = 30 # nb case largeur
H = 30 # nb case hauteur
pix = 20 # taille pixel

snake = [(10, 2),(11, 2),(12, 2)] # snake initiale

direction = (1,0) # déplacement à droite de base

screen = pg.display.set_mode((L*pix, H*pix))
clock = pg.time.Clock()

def damier():
    for i in range(L):
        for j in range(H):
            case = pg.Rect(i*pix, j*pix, pix, pix)
            if (j-i)%2 == 0:
                color = (0,0,0)         # couleur noire
                pg.draw.rect(screen, color, case)
            else:
                color = (255,255,255)   # couleur blanche
                pg.draw.rect(screen, color, case)  

def snake_move(direction):
    headx, heady = snake[-1]
    headx += direction[0]
    heady += direction[1]
    head = (headx, heady)
    snake.append(head)

    del snake[0]

    color = (0, 255, 0)        # couleur verte
    for x,y in snake:
        rect = pg.Rect(x*pix, y*pix, pix, pix)
        pg.draw.rect(screen, color, rect)

def new_fruit():
    a = randint(0,L)
    b = randint(0,H)
    return (a,b)

def afficher_fruit(fruit):
    fruit_rect = pg.Rect(fruit[0]*pix, fruit[1]*pix, pix, pix)
    fruit_color = (255,0,0)         # couleur rouge
    pg.draw.rect(screen, fruit_color, fruit_rect)

def eat(fruit):
    return snake[-1]==fruit

fruit = new_fruit()   # on initialise le fruit
afficher_fruit(fruit) # qu'on affiche
running = True
while running:
    clock.tick(2)
    damier()
    snake_move(direction) # le serpent se déplace

    # pavé long pour fermer l'onglet
    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_q:
                running = False
            if event.key == pg.K_UP and direction != (0,1):
                direction = (0,-1)
            if event.key == pg.K_DOWN and direction != (0,-1):
                direction = (0,1)
            if event.key == pg.K_RIGHT and direction != (-1,0):
                direction = (1,0)
            if event.key == pg.K_LEFT and direction != (1,0):
                direction = (-1,0)
    pg.display.update()


# Enhead on rajoute un appel à pg.quit()
# Cet appel va permettre à Pygame de "bien s'éteindre" et éviter des bugs sous Windows
pg.quit()
