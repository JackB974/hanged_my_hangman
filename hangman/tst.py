import pygame

pygame.init()
screen = pygame.display.set_mode((500, 500))

# Load image
my_image = pygame.image.load("neon.jpg")
my_image = pygame.transform.scale(my_image, (100, 100))  # resize to fit rect

# Create rect (for positioning and collision detection)
rect = pygame.Rect(200, 200, 100, 100)

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill((30, 30, 30))  # background

    # Optionally draw rect border
    pygame.draw.rect(screen, (255, 0, 0), rect, 2)  

    # Draw image inside rect
    screen.blit(my_image, rect.topleft)

    pygame.display.flip()

pygame.quit()