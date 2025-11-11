from circleshape import CircleShape
import pygame
from constants import *
from logger import log_event
import random

class Asteroid(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
    
    def draw(self, screen):
        self.screen = screen 
        pygame.draw.circle(self.screen, "White", self.position, self.radius,LINE_WIDTH)
    
    def update(self, dt):
        self.position += self.velocity * dt 

    def split(self):
        self.kill()
        if self.radius <= ASTEROID_MIN_RADIUS:
            return 
        log_event("asteroid_split")
        random_angel = random.uniform(20.0,50.0)
        new_asteroid1_radius = self.velocity.rotate(random_angel)
        new_asteroid2_radius = self.velocity.rotate(-random_angel)
        new_radius = self.radius - ASTEROID_MIN_RADIUS
        new_asteroid1 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid2 = Asteroid(self.position.x, self.position.y, new_radius)
        new_asteroid1.velocity = new_asteroid1_radius * 1.2 
        new_asteroid2.velocity = new_asteroid2_radius * 1.2 