import pygame

from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player


def main():
    # print(f"Starting Asteroids with pygame version: {pygame.version.ver}\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    delta = 0.0

    # player object
    Starship = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # current game loop
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        # draw the player character
        Starship.update(delta)
        Starship.draw(screen)

        pygame.display.flip()

        delta = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
