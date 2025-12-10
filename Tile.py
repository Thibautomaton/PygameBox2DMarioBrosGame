import pygame.sprite


from settings import *
from Box2D.b2 import polygonShape


class Tile(pygame.sprite.Sprite):

    def __init__(self, x, y, numero, world, tile_group):

        super().__init__()

        self.type = "ground"
        self.w = 50
        self.h = 50

        self.image = pygame.transform.scale(pygame.image.load("Sprites/tilemap/"+str(numero)+".png"), (50, 50))

        tile_group.add(self)

        self.center_x = scalarPixelsToWorld(x + self.w/2)
        self.center_y = scalarPixelsToWorld((HEIGHT-y) -self.h/2)

        self.body = world.CreateStaticBody(
            position=(self.center_x,self.center_y),
            userData=self
        )

        half_w = scalarPixelsToWorld(self.w/2)
        half_h = scalarPixelsToWorld(self.h/2)

        if numero==43:
            ps = polygonShape(vertices=[(-half_w, -half_h), (half_w, -half_h), (half_w, 0)])
        elif numero == 41:
            ps = polygonShape(vertices=[(0, -half_h), (half_w, -half_h), (half_w, half_h*1/3)])
        elif numero==42:
            ps = polygonShape(vertices=[(-half_w, -half_h*1/3), (-half_w, -half_h), (half_w, -half_h), (half_w,half_h)])
        elif numero==44:
            ps = polygonShape(vertices=[(-half_w, half_h*1/3), (-half_w, -half_h), (half_w, half_h), (0, half_h)])

        else:
            box2dW = scalarPixelsToWorld(self.w/2)
            box2dH = scalarPixelsToWorld(self.h/2)

            ps = polygonShape(
                box=(box2dW, box2dH)
            )

        self.body.CreateFixture(
            shape=ps,
            friction=0.01,
            density=1,
            restitution=0
        )

        self.rect = self.image.get_rect()
        self.rect.topleft=(x, y)

