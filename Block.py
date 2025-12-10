import pygame

from settings import *
from Box2D.b2 import polygonShape
from Coin import Coin
from Champ import Champ

class Block(pygame.sprite.Sprite):
    def __init__(self, x, y, type, world, main_group):
        super().__init__()
        self.x = x
        self.y = y

        self.type = type
        self.world = world
        self.main_group = main_group

        self.complete = False


        if type=="blockpiece":
            self.image = pygame.transform.scale(pygame.image.load("Sprites/blocks/block.png"), (50, 50))
            main_group.add(self)

        elif type == "blockobject":
            self.image = pygame.transform.scale(pygame.image.load("Sprites/blocks/myst.png"),(50, 50))
            main_group.add(self)

        self.rect = self.image.get_rect()
        self.rect.topleft = (x, y)

        self.center_x = scalarPixelsToWorld(x + 50/2)
        self.center_y = scalarPixelsToWorld((HEIGHT-y) -50/2)


        self.body = world.CreateStaticBody(
            position = (self.center_x, self.center_y),
            userData = self
        )

        box2dW = scalarPixelsToWorld(50/2)
        box2dH = scalarPixelsToWorld(50/2)

        ps = polygonShape(
            box = (box2dW, box2dH)
        )

        self.body.CreateFixture(
            shape = ps,
            friction = 0.01,
            restitution = 0,
            density = 0.5
        )

    def deblock(self, x, y, coin_group, particles_group):

        if self.type=="blockpiece" and not self.complete:
            coin = Coin(x+20, y-25,  True, coin_group)

            coin.catched()
            coin_group.add(coin)

            self.complete=True

        elif self.type=="blockobject" and not self.complete:

            Champ(x+20, y-35, self.world, self.main_group, particles_group)

            self.complete = True

        self.image = pygame.transform.scale(pygame.image.load("Sprites/blocks/blockcomplete.png"),(50, 50))






