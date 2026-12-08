import pygame
from random import uniform
from logger import log_event
from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen: pygame.Surface) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def kill(self):
        pygame.sprite.Sprite.kill(self)

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        else:
            log_event("asteroid_split")
            angle = uniform(20,50)
            small_ast1_pos = pygame.Vector2.rotate(self.velocity, angle)
            small_ast2_pos = pygame.Vector2.rotate(self.velocity, -angle)
            new_radius = self.radius - ASTEROID_MIN_RADIUS

            new_Asteroid1 = Asteroid(self.position.x,self.position.y, new_radius)
            new_Asteroid2 = Asteroid(self.position.x,self.position.y,new_radius)
            new_Asteroid1.velocity = small_ast1_pos * 1.2

            new_Asteroid2.velocity = small_ast2_pos * 1.2
