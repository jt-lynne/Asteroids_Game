import pygame
from constants import SCREEN_HEIGHT, SCREEN_WIDTH
from logger import log_state
from player import Player

def main():
    print(f"Starting Asteroids with pygame version: {pygame.version.ver}")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")

    # initalize pygame, set screen display, and create clcok
    pygame.init()
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    game_clock = pygame.time.Clock()
    dt = 0

    player = Player(SCREEN_WIDTH / 2, SCREEN_HEIGHT / 2)

    # infinite loop
    while True:
        log_state()

        # lets you quit the game via X in top right
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        
        # filling the screen black (obviously)    
        screen.fill("black")

        # updating twisty-turns
        player.update(dt)

        # re-rendering the player on screen each frame
        player.draw(screen)

        # flip = final reveal of anyting drawn beforehand
        pygame.display.flip()

        # setting FPS to 60
        delta = game_clock.tick(60)
        dt = delta / 1000



# ensures main function is called only when file is run directly
# main won't run if it's imported module
if __name__ == "__main__":
    main()
