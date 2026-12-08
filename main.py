import sys

import pygame

from asteroid import Asteroid
from astrofield import AsteroidField
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_event, log_state
from player import Player
from shot import Shot


def main():
    shots = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    updatable = pygame.sprite. Group()
    drawable = pygame.sprite. Group()
    Shot.containers = (shots, updatable, drawable)
    Player.containers = (updatable,drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = updatable
    player = Player(x=SCREEN_WIDTH/2, y=SCREEN_HEIGHT/2)
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    AsteroidField()
    dt = 0.0
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        updatable.update(dt)
        pygame.Surface.fill(screen, color = "black")
        for draws in drawable:
            draws.draw(screen)
        pygame.display.flip()
        dt = clock.tick(60)/1000
        for asteroid in asteroids:
            for shot in shots:
                if Asteroid.collides_with(asteroid,shot):
                    log_event("asteroid_shot")
                    asteroid.split()
                    shot.kill()
            if Asteroid.collides_with(asteroid,player):
                log_event("player_hit")
                print("Game over!")
                sys.exit()
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}\nScreen height: {SCREEN_HEIGHT}")

if __name__ == "__main__":
    main()
