import pygame
import math


from settings import *
from MovingThing import MovingThing

class Enemy(MovingThing):
    def __init__(self, x, y, world, main_group):
        w = 64
        h = 64
        super().__init__(x, y, w, h, world)

        self.type = "enemy"
        self.color = (255, 0, 0)
        self.speed = 1.5
        self.direction = 1

        self.dead = False

        self.walking_sprites = []
        self.smashing_sprites = []
        for i in range(1, 7):
            self.walking_sprites.append(pygame.transform.scale(pygame.image.load("Sprites/goomba-walking/goombaW"+str(i)+".png"), (64, 64)))

        for i in range(1, 5):
            self.smashing_sprites.append(pygame.transform.scale(pygame.image.load("Sprites/goomba-smash/goomba-smash"+str(i)+".png"), (64, 40)))

        self.current_sprite=0

        self.image = self.walking_sprites[self.current_sprite]
        self.rect = self.image.get_rect()
        main_group.add(self)


    def update(self):
        if not self.dead:
            self.animate(self.walking_sprites, 0.05)
            vx, vy = self.body.linearVelocity

            if vx ==0:
                self.invert_direction()
            self.body.linearVelocity = (-self.speed *self.direction, vy)

        if self.dead:
            self.animate(self.smashing_sprites, 0.25)

    def invert_direction(self):
        self.direction *=-1
        self.current_sprite =0

    def animate(self, sprite_list, speed):

        angle_degrees = math.degrees(self.body.angle)
        if not self.dead:
            self.current_sprite = (self.current_sprite + speed) % len(sprite_list)
        if self.dead and self.current_sprite<3:
            self.current_sprite=(self.current_sprite + speed) % len(sprite_list)

        if self.direction>0:
            self.image = pygame.transform.rotate(sprite_list[int(self.current_sprite)], angle_degrees)
        elif self.direction<0:
            self.image = pygame.transform.rotate(pygame.transform.flip(sprite_list[int(self.current_sprite)], True, False), angle_degrees)

        self.rect = self.image.get_rect(center=worldToPixels(self.body.position))

    def die(self):
        self.dead = True
        self.current_sprite=0

        impulse = (0, 5)
        self.body.ApplyLinearImpulse(
            impulse = impulse,
            point = self.body.worldCenter,
            wake = True
        )

