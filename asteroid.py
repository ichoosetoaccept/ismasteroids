import random

import pygame

from circleshape import CircleShape
from constants import ASTEROID_MIN_RADIUS, LINE_WIDTH
from logger import log_event


class Asteroid(CircleShape):
    def __init__(self, x: float, y: float, radius: float) -> None:
        super().__init__(x, y, radius)

    def draw(self, screen) -> None:
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt: float) -> None:
        self.position += self.velocity * dt

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return
        log_event("asteroid_split")
        random_angle = random.uniform(20, 50)

        smaller_asteroid_velocity1 = self.velocity.rotate(random_angle)
        smaller_asteroid_velocity2 = self.velocity.rotate(random_angle * -1)

        smaller_asteroid_radius = self.radius - ASTEROID_MIN_RADIUS

        smaller_asteroid1 = Asteroid(self.position.x, self.position.y, smaller_asteroid_radius)
        smaller_asteroid2 = Asteroid(self.position.x, self.position.y, smaller_asteroid_radius)

        smaller_asteroid1.velocity = smaller_asteroid_velocity1 * 1.2
        smaller_asteroid2.velocity = smaller_asteroid_velocity2 * 1.2
