import pygame


def hanged_man(screen, center_x, center_y):

    for x in range(12):
        x += 1
        # Body
        pygame.draw.line(screen, "WHITE", (center_x, center_y - 50), (center_x, center_y + 150), 3)

        # Arms
        pygame.draw.line(screen, "WHITE", (center_x, center_y), (center_x + 100, center_y + 50), 3)
        pygame.draw.line(screen, "WHITE", (center_x, center_y), (center_x - 100, center_y + 50), 3)

        # Legs
        pygame.draw.line(screen, "WHITE", (center_x, center_y + 150), (center_x - 80, center_y + 300), 3)
        pygame.draw.line(screen, "WHITE", (center_x, center_y + 150), (center_x + 80, center_y + 300), 3)

        #head
        pygame.draw.circle(screen, (255, 255, 255), (center_x, center_y - 100), 50, 2)








    