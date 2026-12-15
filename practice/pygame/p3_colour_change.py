
import random
import pygame

pygame.init()

screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("P3 - Colour Change")

WHITE = (255, 255, 255)
background_color = WHITE

running = True
clock = pygame.time.Clock()

while running:

    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

        if event.type == pygame.KEYDOWN:

            # Change to a random colour using SPACE
            if event.key == pygame.K_SPACE:
                background_color = (
                    random.randint(0, 255),
                    random.randint(0, 255),
                    random.randint(0, 255)
                )

            # Extra: R, G and B keys
            elif event.key == pygame.K_r:
                background_color = (255, 0, 0)

            elif event.key == pygame.K_g:
                background_color = (0, 255, 0)

            elif event.key == pygame.K_b:
                background_color = (0, 0, 255)

    screen.fill(background_color)

    pygame.display.flip()
    clock.tick(60)

pygame.quit()
