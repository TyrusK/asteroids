from circleshape import CircleShape
from constants import LINE_WIDTH
import pygame
import random
from logger import log_event
from constants import ASTEROID_MIN_RADIUS

class Asteroid(CircleShape):

    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)

    def draw(self, screen):
        pygame.draw.circle(screen, "white", self.position, self.radius, LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity * dt

    def split(self):
        log_event("asteroid_split")
        if self.radius >= ASTEROID_MIN_RADIUS:
            angle = random.uniform(20, 50)
            v1 = self.velocity.rotate(angle)
            v2 = self.velocity.rotate(-angle)
            radius = self.radius - ASTEROID_MIN_RADIUS
            a1 = Asteroid(self.position[0], self.position[1], radius)
            a2 = Asteroid(self.position[0], self.position[1], radius)
            a1.velocity = v1 * 1.2
            a2.velocity = v2 * 1.2
        self.kill()
