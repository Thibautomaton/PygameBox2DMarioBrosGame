import pygame.sprite
from pygame.math import Vector2 as vector

import random

from settings import pixelsToWorld


class ParticleSystem():
    def __init__(self, location):
        self.origin = location

        self.particles = []
        self.world_pos = pixelsToWorld(location)

        self.gravity = vector(0, 1)


    def addParticle(self, particle_group):
        self.particles.append(Particle(self.origin))
        particle_group.add(self.particles[-1])

    def update_origin(self, location):
        self.origin = location

    def applyForce(self, force):
        for p in self.particles:
            p.applyForce(force)

    def run(self):

        for p in self.particles:
            p.applyForce(self.gravity)

        self.particles = [p for p in self.particles if not p.isDead()]


class Particle(pygame.sprite.Sprite):
    def __init__(self, location):
        super().__init__()
        self.w = 50
        self.h = 50

        self.mass = 5
        self.image = pygame.transform.scale(pygame.image.load("particle2.png").convert_alpha(), (self.w, self.h))

        self.world_pos = pixelsToWorld(location)
        self.location = location

        self.velocity = vector(0, 0)
        self.acceleration = vector(random.uniform(-7, 7), random.uniform(-8, 8))

        self.display_surface = pygame.display.get_surface()

        self.lifespan = 10

        self.rect = self.image.get_rect(center=(location.x, location.y))

    def update(self):
        self.lifespan -=2
        self.image.set_alpha(0 +self.lifespan*20)

        self.velocity+=self.acceleration
        self.location+=self.velocity

        self.world_pos = pixelsToWorld(self.location)

        self.acceleration*=0

        self.rect = self.image.get_rect(center=(self.location.x, self.location.y))

    def applyForce(self, force):
        f = force
        self.acceleration +=f



    def isDead(self):
        if self.lifespan<=0:
            return True

        else:
            return False








