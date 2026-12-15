
import pygame

pygame.init()

WIDTH = 600
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("P1 - Bouncing Ball")

WHITE = (255, 255, 255)
BLUE = (0, 100, 255)

ball_x = 100
ball_y = 100
ball_radius = 20

speed_x = 4
speed_y = 4

clock = pygame.time.Clock()
running = True

while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    ball_x += speed_x
    ball_y += speed_y

    # Bounce off the left and right walls
    if ball_x - ball_radius <= 0 or ball_x + ball_radius >= WIDTH:
        speed_x = -speed_x

    # Bounce off the top and bottom walls
    if ball_y - ball_radius <= 0 or ball_y + ball_radius >= HEIGHT:
        speed_y = -speed_y

    screen.fill(WHITE)
    pygame.draw.circle(screen, BLUE, (ball_x, ball_y), ball_radius)

    pygame.display.update()
    clock.tick(60)

pygame.quit()
