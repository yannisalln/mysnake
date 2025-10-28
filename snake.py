import pygame as pg

pg.init()

L = 30 # nb case largeur
H = 30 # nb case hauteur
pix = 20 # taille pixel

screen = pg.display.set_mode((L*pix, H*pix))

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

def snake():
    # les coordonnées du corps du serpent
    snake = [
        (10*pix, 2*pix),
        (11*pix, 2*pix),
        (12*pix, 2*pix),
        ]
    
    for x,y in snake:
        rect = pg.Rect(x, y, pix, pix)
        color = (0, 255, 0)        # couleur verte
        pg.draw.rect(screen, color, rect)


running = True
while running:
    damier()
    snake()

    for event in pg.event.get():
        if event.type == pg.QUIT:
            running = False
        elif event.type == pg.KEYDOWN:
            if event.key == pg.K_q:
                running = False

           

    pg.display.update()


# Enfin on rajoute un appel à pg.quit()
# Cet appel va permettre à Pygame de "bien s'éteindre" et éviter des bugs sous Windows
pg.quit()
