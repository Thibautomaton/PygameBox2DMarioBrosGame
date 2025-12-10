# This is a sample Python script.
import sys

# Press Shift+F10 to execute it or replace it with your code.
# Press Double Shift to search everywhere for classes, files, tool windows, actions, and settings.

import pygame
import Box2D
from settings import *
from player import Player
from ContactListener import ContactListener
from enemy import Enemy
from Game import Game
from Tile import Tile
from Coin import Coin
from Block import Block
from Particle import Particle, ParticleSystem
from pygame.math import Vector2 as vector
from settings import Camera

pygame.init()

display_surface = pygame.display.set_mode((WIDTH, HEIGHT))

clock = pygame.time.Clock()

world = Box2D.b2World(gravity = (0, -10), doSleep=False)

tile_map = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 21, 22, 23, 24, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 7, 8, 10, 0, 0, 0, 0, 0, 0, 21],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 6, 7, 8, 10, 0, 0, 0, 0, 0, 0, 6],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 25, 12, 13, 26, 99, 0, 0, 0, 99, 0, 25],
[0, 0, 0, 0, 0, 0, 0, 0, 111, 112, 111, 0, 0, 0, 0, 0, 0, 0, 0, 0, 99, 41, 42, 32, 33, 34, 32, 33, 34, 32, 33, 34, 32, 33, 34, 32, 33, 34, 32, 33, 34],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 43, 44, 46, 35,0, 0, 0, 0, 0, 0,  0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 41, 42, 45, 47, 48, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 88, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 99, 0, 43, 44, 46, 49, 50, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0  , 0, 0 ],
[33, 34, 32, 33, 34, 32, 33, 34, 32, 33, 34, 32, 33, 34, 32, 33, 34, 45, 47, 48, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
[0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]
]


my_main_tile_group = pygame.sprite.Group()

coin_group = pygame.sprite.Group()

particles_group = pygame.sprite.Group()

enemies = []

for i in range(len(tile_map)):
    for j in range(len(tile_map[0])):
        if 0<tile_map[i][j]<=51:
            Tile(j*50, i*50, tile_map[i][j], world, my_main_tile_group)
        elif tile_map[i][j]==99:
            enemies.append(Enemy(j*50, i*50, world, my_main_tile_group))
        elif tile_map[i][j]==111:
            Block(j*50, i*50, "blockpiece", world, my_main_tile_group)
        elif tile_map[i][j]==112:
            Block(j*50, i*50, "blockobject", world, my_main_tile_group)


player = Player(50, HEIGHT-150, 50, 100, world, my_main_tile_group)



# enemies.append(Enemy(2*WIDTH/3, HEIGHT-120, world, my_main_tile_group))

game = Game(player, coin_group, my_main_tile_group, particles_group, world)

world.contactListener = ContactListener(player, enemies, game)

coins = []

coins.append(Coin(150, 700, True, coin_group))
coins.append(Coin(200, 700, True, coin_group))
coins.append(Coin(250, 700, True, coin_group))


gravity = vector(0, 0.5)

camera = Camera(screen_width=2050, screen_height=900, ppm=30)
camera.follow(player)

fg_sky = pygame.image.load('fg_sky.png').convert_alpha()
bg_sky = pygame.image.load('bg_sky.png').convert_alpha()

sky_width = bg_sky.get_width()

padding = WIDTH//2
map_width = 50*len(tile_map[0]) #tilewidth*numberof tiles

print(map_width)
sky_num = map_width//sky_width +1
print(sky_num)


while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()

        if event.type==pygame.KEYDOWN and event.key==pygame.K_SPACE:
            player.jump(11)

    world.Step(STEP, 6, 2)
    dt =clock.tick(TARGET_FPS) /1000
    display_surface.fill((252, 162, 66))


    for x in range(sky_num):
        x_pos = -padding+ (x*sky_width)

        world_pos = pixelsToWorld((x_pos, 250))
        x_pos, y_pos = camera.parallax_screen(world_pos, 0.3)
        display_surface.blit(bg_sky, (x_pos, y_pos+250))

    for x in range(sky_num):
        x_pos = -padding + (x*sky_width)
        world_pos = pixelsToWorld((x_pos, 300))
        x_pos, y_pos = camera.parallax_screen(world_pos, 0.6)
        display_surface.blit(fg_sky, (x_pos, y_pos+300))




    # if pygame.mouse.get_pressed()[0]:
    #     x, y = pygame.mouse.get_pos()
    #     mouse_world = camera.screen_to_world((x, y))
    #     ps = ParticleSystem(vector(mouse_world[0], mouse_world[1]))
    #     ps.update_origin(vector(mouse_world[0], mouse_world[1]))
    #     ps.addParticle(particles_group)
    #
    #     ps.run()




    game.update()
    game.draw()

    #INSIDE GAME LOOP

    keys = pygame.key.get_pressed()

    player.update_ground_normal()
    player.handle_input(keys)
    player.keep_upright(dt)

    particles_group.update()
    for sprite in particles_group:
        camera.apply_sprite(sprite)
        display_surface.blit(sprite.image, sprite.rect)

    my_main_tile_group.update()
    for sprite in my_main_tile_group:
        camera.apply(sprite)
        display_surface.blit(sprite.image, sprite.rect)

    coin_group.update()
    for sprite in coin_group:
        camera.apply_sprite(sprite)
        display_surface.blit(sprite.image, sprite.rect)



    # particles_group.draw(display_surface)

    #
    # my_main_tile_group.draw(display_surface)
    #
    # coin_group.update()
    # coin_group.draw(display_surface)





    pygame.display.update()




# See PyCharm help at https://www.jetbrains.com/help/pycharm/
