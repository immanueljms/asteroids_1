import pygame
from circleshape import CircleShape
import constants
from logger import log_event
import random



class Asteroid(CircleShape):
    def __init__(self,x,y,radius):
        super().__init__(x,y,radius)
        

    def draw(self, surface ):
        pygame.draw.circle(surface , "white",self.position, self.radius,constants.LINE_WIDTH)

    def update(self, dt):
        self.position += self.velocity*dt   

    def split(self):
        self.kill()
        if self.radius <= constants.ASTEROID_MIN_RADIUS :
            return 
        else:
            log_event("asteroid_split") 
            random_angle = random.uniform(20,50)
            asteroid_1_vel = self.velocity.rotate(random_angle)
            asteroid_2_vel = self.velocity.rotate(-random_angle)
            new_radius = self.radius - constants.ASTEROID_MIN_RADIUS
            asteroid_1 = Asteroid(self.position.x , self.position.y , new_radius)
            asteroid_1.velocity = asteroid_1_vel * 1.2
            asteroid_2 = Asteroid(self.position.x , self.position.y , new_radius)
            asteroid_2.velocity = asteroid_2_vel * 1.2
             


        
