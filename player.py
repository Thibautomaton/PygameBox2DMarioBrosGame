import math

import pygame

from settings import *
from Box2D.b2 import polygonShape
from MovingThing import MovingThing


class Player(MovingThing):
    def __init__(self, x, y, w, h, world, main_group):

        super().__init__(x, y, w, h, world)

        self.x = x
        self.y = y
        self.type = "player"
        self.speed = 8
        self.world = world
        self.main_group = main_group
        self.walking_right_sprites = []

        self.walking_left_sprites = []

        self.jumping_sprites = []

        self.idle_sprites = []

        self.current_sprite=0
        self.little = True


        for i in range(1, 5):
            self.walking_right_sprites.append(pygame.transform.scale(pygame.image.load("Sprites/mario-walking/right"+str(i)+".png"), (64, 100)))

        for i in range(1, 5):
            self.walking_left_sprites.append(
                pygame.transform.scale(pygame.image.load("Sprites/mario-walking/left" + str(i) + ".png"), (64, 100)))

        for i in range(1, 5):
            self.idle_sprites.append(pygame.transform.scale(pygame.image.load("Sprites/Mario-idle/idle_"+str(i)+".png"), (64, 100)))

        self.jumping_sprites.append(pygame.transform.scale(pygame.image.load("Sprites/Mario-idle/idle_1.png"), (64, 100)))

        self.image = self.walking_right_sprites[self.current_sprite]
        self.rect = self.image.get_rect(center=(self.x, self.y))
        main_group.add(self)

    def handle_input(self, keys):
        vx, vy =  self.body.linearVelocity



        if keys[pygame.K_LEFT] or keys[pygame.K_q]:
            self.body.linearVelocity = (-self.speed, vy)

        elif keys[pygame.K_RIGHT] or keys[pygame.K_d]:
            self.body.linearVelocity = (self.speed, vy)

        else:
            self.body.linearVelocity = (vx*0.8, vy)

        if self.body.angularVelocity>=30:
            self.body.angularVelocity=0



    def jump(self, amplify):
        if self.on_ground:
            print("JUMPP")
            vx, vy = self.body.linearVelocity
            self.body.linearVelocity = (vx, max(vy, 0))
            impulse = self.body.mass * amplify
            self.body.ApplyLinearImpulse((0, impulse), self.body.worldCenter, True)


    def update(self):
        self.x, self.y = worldToPixels(self.body.position)
        if self.on_ground:
            vx, vy = self.body.linearVelocity

            if -0.1<vx <0.1:
                self.animate(self.idle_sprites, 0.1)
            elif vx>0:
                self.animate(self.walking_right_sprites, 0.1)
            elif vx<0:
                self.animate(self.walking_left_sprites, 0.1)

        else:
            self.animate(self.jumping_sprites, 1)


    def animate(self, sprite_list, speed):

        self.current_sprite = (self.current_sprite + speed) % len(sprite_list)



        angle_degrees = math.degrees(self.body.angle)

        rotated_image = pygame.transform.rotate(sprite_list[int(self.current_sprite)], angle_degrees)

        self.image = rotated_image

        self.rect = self.image.get_rect(center=worldToPixels(self.body.position))


    def up_size(self, factor, world):
        pos = self.body.position
        vel = self.body.linearVelocity
        angle = self.body.angle
        self.little = False

        world.DestroyBody(self.body)
        self.main_group.remove(self)

        self.w *= factor
        self.h *= factor


        self.body = self.world.CreateDynamicBody(
            position=pos,
            angle = angle,
            userData=self
        )

        box2dW = scalarPixelsToWorld(self.w / 2)
        box2dH = scalarPixelsToWorld(self.h / 2)
        ps = polygonShape(box=(box2dW, box2dH))
        self.body.CreateFixture(shape=ps, friction=0.01, density=0.5, restitution=0)

        sensor_height = 0.05  # in meters
        sensor_half_w = scalarPixelsToWorld(self.w / 2) - 0.2
        sensor_half_h = sensor_height / 2

        self.feet_sensor = self.body.CreateFixture(
            shape=polygonShape(box=(sensor_half_w, sensor_half_h, (0, scalarPixelsToWorld(-self.h/2)), 0)),
            isSensor=True
        )


        # Restore velocity
        self.body.linearVelocity = vel

        def scale_list(sprites, factor):
            return [
                pygame.transform.scale(s, (int(s.get_width() * factor), int(s.get_height() * factor)))
                for s in sprites
            ]

        self.walking_right_sprites = scale_list(self.walking_right_sprites, factor)
        self.walking_left_sprites = scale_list(self.walking_left_sprites, factor)
        self.idle_sprites = scale_list(self.idle_sprites, factor)
        self.jumping_sprites = scale_list(self.jumping_sprites, factor)

        # reset current image
        self.image = self.walking_right_sprites[int(self.current_sprite)]
        self.rect = self.image.get_rect(center=worldToPixels(self.body.position))

        self.main_group.add(self)



    # def display(self):
    #
    #
    #     rect_surface = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
    #
    #     pygame.draw.rect(rect_surface, self.color, (0, 0, self.w, self.h))
    #
    #     angle_degrees = math.degrees(self.body.transform.angle)
    #
    #     rotated_surface = pygame.transform.rotate(rect_surface, angle_degrees)
    #
    #     rotated_rect = rotated_surface.get_rect(center=worldToPixels(self.body.transform.position))
    #
    #     self.display_surface.blit(rotated_surface, rotated_rect)
    #
    #     #draw feet
    #     sensor_half_w = self.w / 2
    #     sensor_height_px = scalarWorldToPixels(0.05)  # same as in fixture
    #
    #     sensor_surface = pygame.Surface((self.w, self.h), pygame.SRCALPHA)
    #
    #     color = (255, 0, 0) if self.on_ground else (255, 255, 0)
    #     pygame.draw.rect(sensor_surface, color, (scalarWorldToPixels(0.2), self.h - sensor_height_px, self.w-2*scalarWorldToPixels(0.2), sensor_height_px))
    #
    #
    #     rotated_surface = pygame.transform.rotate(sensor_surface, angle_degrees)
    #
    #     rotated_rect = rotated_surface.get_rect(center=worldToPixels(self.body.position))
    #
    #     self.display_surface.blit(rotated_surface, rotated_rect)