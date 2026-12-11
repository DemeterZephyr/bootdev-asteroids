import sys

import pygame

from asteroid import Asteroid
from asteroidfield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    # print(f"Starting Asteroids with pygame version: {pygame.version.ver}\nScreen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    clock = pygame.time.Clock()
    delta = 0.0

    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()

    # player object
    # player = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    # shots = Shot(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # enemy sprite container
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)

    AsteroidField.containers = updatable
    AsteroidField()

    # current game loop
    while True:
        log_state()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return

        screen.fill("black")
        # draw the player character
        updatable.update(delta)

        for asteroid in asteroids.sprites():
            collision = asteroid.collides_with(player)
            # shot_collision = shots.collides_with(asteroid)

            if collision:
                log_event("player_hit")
                print("Game over!")
                sys.exit()

            for shot in shots:
                shot_collision = shot.collides_with(asteroid)

                if shot_collision:
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()

        for sprite in drawable:
            sprite.draw(screen)

        pygame.display.flip()

        delta = clock.tick(60) / 1000


if __name__ == "__main__":
    main()
