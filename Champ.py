from MovingThing import MovingThing
import pygame

from Particle import ParticleSystem
from pygame.math import Vector2 as vector

from settings import *

class Champ(MovingThing):
    def __init__(self, x, y, world, main_group, particles_group):
        w = 50
        h = 50
        super().__init__(x, y, w, h, world)

        self.type = "champ"

        self.speed = 3
        self.direction = 1

        self.ps = ParticleSystem(vector(x, y))

        self.image = pygame.transform.scale(pygame.image.load("Sprites/champ.png"), (w, h))

        self.world_pos = pixelsToWorld((x, y))

        self.rect = self.image.get_rect(center = (x, y))

        self.particles_group = particles_group

        main_group.add(self)

    def update(self):

        vx, vy = self.body.linearVelocity

        if vx == 0:
            self.invert_direction()
        self.body.linearVelocity = (-self.speed * self.direction, vy)

        self.rect =self.image.get_rect(center=worldToPixels(self.body.position))

        for i in range(3):
            self.ps.addParticle(self.particles_group)
        self.ps.update_origin(vector(worldToPixels((self.body.position.x, self.body.position.y))))
        if vx>0:
            self.ps.applyForce(vector(0.25, 0))
        else:
            self.ps.applyForce(vector(-0.25, 0))

        self.ps.run()

    def invert_direction(self):
        self.direction*=-1


