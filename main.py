import pygame
import sys
from constants import *
from logger import log_state
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from logger import log_event
from shot import Shot
def main():
    pygame.init()
    clock = pygame.time.Clock()
    dt = 0
    updatable  = pygame.sprite.Group()
    drawable   = pygame.sprite.Group()
    shots = pygame.sprite.Group()
    Shot.containers = (shots,updatable, drawable)

    Player.containers = (updatable, drawable)
    player = Player(SCREEN_WIDTH/2, SCREEN_HEIGHT/2, shots_group=shots)
    
    print(f"Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}\n"
          f"Screen height: {SCREEN_HEIGHT}"
        )
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))

    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable) 
    AsteroidField.containers = (updatable,)
    asteroid_field = AsteroidField()

    

    while True:
        log_state()
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
            
        screen.fill("black")

        for object in drawable:
            object.draw(screen)

        updatable.update(dt)

        if player.cooldown > 0.0:
            player.cooldown = max(0.0, player.cooldown -dt)

        for object in asteroids:
            if player.collides_with(object):
               log_event("player_hit")
               print("Game over !")
               sys.exit()
            for shot in shots:
                if shot.collides_with(object):
                    log_event("asteroid_shot")
                    pygame.sprite.Sprite.kill(shot)
                    pygame.sprite.Sprite.kill(object)
            

        pygame.display.flip()

        dt = clock.tick(60) / 1000
if __name__ == "__main__":
    main()
