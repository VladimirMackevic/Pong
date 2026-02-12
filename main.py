import pygame, random
from sys import exit

pygame.init()
screen = pygame.display.set_mode((1440, 1080))
pygame.display.set_caption("Pong")
clock = pygame.time.Clock()

#Variables for players and the ball. Names of the variables are self-explanatory.
rectangle_color = (255, 255, 255)
rectangle = pygame.Rect(100, 500, 50, 150)
rectangle_2 = pygame.Rect(1300, 500, 50, 150)
circle_x = 700
circle_y = 550
circle_radius = 20

player_speed = 5
ball_speed = 3

direction_x = random.choice([-1, 1])
direction_y = random.choice([-1, 1])

while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            exit()

# Player/rectangle setup and controls
    keys = pygame.key.get_pressed()
    if keys[pygame.K_w]:
        rectangle.y -= player_speed
    if keys[pygame.K_s]:
        rectangle.y += player_speed

    keys = pygame.key.get_pressed()
    if keys[pygame.K_UP]:
        rectangle_2.y -= player_speed
    if keys[pygame.K_DOWN]:
        rectangle_2.y += player_speed

    if rectangle.top < 0:
        rectangle.top = 0
    if rectangle.bottom > 1080:
        rectangle.bottom = 1080
    if rectangle_2.top < 0:
        rectangle_2.top = 0
    if rectangle_2.bottom > 1080:
        rectangle_2.bottom = 1080

    screen.fill((0, 0, 0))

    pygame.draw.rect(screen, rectangle_color, rectangle)
    pygame.draw.rect(screen, rectangle_color, rectangle_2)

    #Ball setup
    pygame.draw.circle(screen, rectangle_color, (circle_x,circle_y), circle_radius)

    circle_x += direction_x * ball_speed
    circle_y += direction_y * ball_speed

    if circle_y - circle_radius <= 0 or circle_y + circle_radius >= 1080:
        direction_y *= -1

    pygame.display.update()
    clock.tick(60)   