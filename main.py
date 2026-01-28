import pygame
import sys
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state, log_event
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # initalize pygame, set screen display, and create clcok
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0

    # creating new groups to hold updatable/drawable/asteroid objects
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    asteroids = pygame.sprite.Group()
    shots = pygame.sprite.Group()

    # adding class instances to Groups
    Player.containers = (updatable, drawable)
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    Shot.containers = (shots, drawable, updatable)

    # create player instance, starting at middle of screen & the asteroid field
    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)
    field = AsteroidField()

    # infinite loop
    while True:
        log_state()

        # lets you quit the game via X in top right
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # filling the screen black (obviously)    
        screen.fill("black")

        # updating the updatable objects
        updatable.update(dt)

        # Checking for player collision with asteroids, if so, loser!
        for asteroid in asteroids:
            if asteroid.collides_with(player):
                log_event("player_hit")
                print("Game Over!")
                sys.exit()

        # Checking for asteroid collision with shots, if so, poof!
        for asteroid in asteroids:
            for shot in shots:
                if shot.collides_with(asteroid):
                    log_event("asteroid_shot")
                    shot.kill()
                    asteroid.split()


        # re-rendering the drawable objects (i.e. player) on screen each frame
        for obj in drawable:
            obj.draw(screen)

        # flip = final reveal of anyting drawn beforehand
        pygame.display.flip()

        # setting FPS to 60
        delta = game_clock.tick(60)
        dt = delta / 1000



# ensures main function is called only when file is run directly
# main won't run if it's imported module
if __name__ == "__main__":
    main()
