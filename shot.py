import constants 
from circleshape import CircleShape
import pygame

class Shot(CircleShape):
    def __init__(self, x, y, radius):
        super().__init__(x, y, radius)
        self.velocity = pygame.Vector2(0, 0)

    def draw(self, surface ):
        pygame.draw.circle(surface , "white",self.position, self.radius,constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt   
    
