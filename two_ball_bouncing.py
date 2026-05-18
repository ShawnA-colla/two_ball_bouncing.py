import pygame
import random

pygame.init()

white = (255,255,255)
black = (0,0,0)

width = 800
height = 600

circle1 = pygame.Rect(random.randint(20, width-20),random.randint(20, height-20),20, 20)

circle2 = pygame.Rect(random.randint(20, width-20),random.randint(20, height-20),20, 20)

circle1_speed_x = 10
circle1_speed_y = 10
circle2_speed_x = 10
circle2_speed_y = 10

display = pygame.display.set_mode((width,height))

running = True
clock = pygame.time.Clock()

while running:
    clock.tick(60)
    display.fill(black)

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    circle1.x += circle1_speed_x
    circle1.y += circle1_speed_y

    circle2.x += circle2_speed_x
    circle2.y += circle2_speed_y

    if circle1.left <= 0 or circle1.right >= width:
        circle1_speed_x *= -1

    if circle2.left <= 0 or circle2.right >= width:
        circle2_speed_x *= -1

    if circle1.bottom >= height:
        circle1.bottom = height
        circle1_speed_y *= -1

    if circle2.bottom >= height:
        circle2.bottom = height
        circle2_speed_y *= -1

    if circle1.top <= 0:
        circle1.top = 0
        circle1_speed_y *= -1

    if circle2.top <= 0:
        circle2.top = 0
        circle2_speed_y *= -1 
    if circle1.colliderect(circle2):
        circle1_speed_x *= -1
        circle1_speed_y *= -1
        circle2_speed_x *= -1
        circle2_speed_y *= -1 

    pygame.draw.ellipse(display, white, circle1)
    pygame.draw.ellipse(display, white, circle2)

    pygame.display.update()

pygame.quit()



