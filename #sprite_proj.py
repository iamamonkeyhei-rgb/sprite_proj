#sprite_proj
import pygame
pygame.init()

def color_set(c):
    return pygame.Color(c)

width,height = 500,400
screen = pygame.display.set_mode((width,height))
pygame.display.set_caption("Boundary Check")

x,y = 50,50
swidth,sheight = 100,75
speed = 4
mwidth,mheight = width-swidth,height-sheight
color = color_set('white')

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    pressed = pygame.key.get_pressed()

    if pressed[pygame.K_RSHIFT]:speed = 10
    if pressed[pygame.K_RCTRL]:speed = 4

    if pressed[pygame.K_LEFT]: x -= speed
    if pressed[pygame.K_RIGHT]: x += speed
    if pressed[pygame.K_UP]: y -= speed
    if pressed[pygame.K_DOWN]: y += speed

    x = min(max(0,x),mwidth)
    y = min(max(0,y),mheight)

    if x == 0: color = color_set('green')
    elif x == mwidth: color = color_set('yellow')
    elif y == 0: color = color_set('red')
    elif y == mheight: color = color_set('blue')
    else: color = color_set('white')

    screen.fill(color_set('black'))

    pygame.draw.circle(screen,color_set('purple'),(200,200),40)
    pygame.draw.circle(screen,color_set('pink'),(300,200),40,4)

    sprite = pygame.Rect(x,y,swidth,sheight)
    pygame.draw.rect(screen,color,sprite)
    pygame.display.flip()
    clock.tick(60)
pygame.quit()