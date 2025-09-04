import sys
import pygame
from constants import *
from player import Player
from asteroid import Asteroid
from asteroidfield import AsteroidField
from shot import Shot

def main():
    # Initialize Pygame
    pygame.init()
    print("Starting Asteroids!")
    print(f"Screen width: {SCREEN_WIDTH}")
    print(f"Screen height: {SCREEN_HEIGHT}")
    # Set up display
    screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
    # Create Clock object
    game_clock = pygame.time.Clock()
    dt = 0
    target_fps = 60
    # Create groups
    updatable = pygame.sprite.Group()
    drawable = pygame.sprite.Group()
    Player.containers = (updatable, drawable)
    asteroids = pygame.sprite.Group()
    Asteroid.containers = (asteroids, updatable, drawable)
    AsteroidField.containers = (updatable)
    shots = pygame.sprite.Group()
    Shot.containers = (shots, updatable, drawable)
    # Create AsteroidField object
    asteroid_field = AsteroidField()
    # Create Player object
    x = SCREEN_WIDTH / 2
    y = SCREEN_HEIGHT / 2
    player = Player(x, y)
    # Main game loop
    while True:
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return
        screen.fill("black")
        # update
        updatable.update(dt)
        # check for collision
        for asteroid in asteroids:
            # player collision
            if (asteroid.checkCollision(player)):
                print("Gamer over!")
                sys.exit()
            # bullet collision
            for shot in shots:
                if (asteroid.checkCollision(shot)):
                    shot.kill()
                    asteroid.split()
        # draw
        for d in drawable:
            d.draw(screen)
        pygame.display.flip()
        dt = game_clock.tick(target_fps) / 1000

if __name__ == "__main__":
    main()
    