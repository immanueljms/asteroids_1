import pygame 
import player   
import constants 
from logger import log_state , log_event
import asteroid
import asteroidfield
import sys
import shot
def main():
    print("Starting Asteroids...")
    print(f"Screen width: {constants.SCREEN_WIDTH}")
    print(f"Screen height: {constants.SCREEN_HEIGHT}")
    pygame.init()
    screen = pygame.display.set_mode((constants.SCREEN_WIDTH, constants.SCREEN_HEIGHT))
    clock = pygame.time.Clock()
    dt =0
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    shot.Shot.containers = (updatable,drawable, shots)
    asteroid.Asteroid.containers = (asteroids, updatable, drawable)
    player.Player.containers = (updatable, drawable)
    asteroidfield.AsteroidField.containers = updatable
    ply = player.Player(constants.SCREEN_WIDTH/2 , constants.SCREEN_HEIGHT/2)
    af = asteroidfield.AsteroidField()
    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
          
        screen.fill("black")
         
        updatable.update(dt)
        for asterod in asteroids:
            for sht in shots :
                if asterod.collides_with(sht):
                    log_event("asteroid_shot")
                    sht.kill()
                    asterod.split()

            if ply.collides_with(asterod):
                log_event("player_hit")
                print("Game over!")
                sys.exit()

        for obj in drawable:
            obj.draw(screen)   
        pygame.display.flip()
        dt = clock.tick(60)/1000
        
        



if __name__ == "__main__":
    main()
