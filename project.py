import pygame
import sys

pygame.init()

WINDOW_WIDTH, WINDOW_HEIGHT = 500, 500
screen = pygame.display.set_mode((WINDOW_WIDTH, WINDOW_HEIGHT))
pygame.display.set_caption("My first game screen")

GREY = (58, 58, 58)

image = pygame.image.load("player.png")
image = pygame.transform.scale(image, (300, 300))
image_x = (WINDOW_WIDTH - 300) // 2
image_y = (WINDOW_HEIGHT - 300) // 2

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(GREY)
    screen.blit(image, (image_x, image_y))
    pygame.display.flip()

pygame.quit()
sys.exit()