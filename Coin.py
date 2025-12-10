import pygame.sprite
from settings import *

class Coin(pygame.sprite.Sprite):
    id = 0
    def __init__(self, x, y, placed, coin_group):
        super().__init__()
        self.current_sprite=0
        self.placed = placed

        self.x = x
        self.y = y

        self.coin_id = Coin.id
        Coin.id+=1

        self.world_pos = pixelsToWorld((x, y))

        self.catch = False


        self.animation_sprites = []

        for i in range(1, 7):
            self.animation_sprites.append(pygame.transform.scale(pygame.image.load("Sprites/Coin/Coin"+str(i)+".png"), (40, 40)))

        self.image = self.animation_sprites[self.current_sprite]
        self.rect = self.image.get_rect(center=(x, y))

        self.coin_group = coin_group
        self.coin_group.add(self)

        self.round=0


    def update(self):

        # self.world_pos = pixelsToWorld(self.)
        if not self.catch:
            self.animate(0.1)
        else:
            if self.round<=4:
                self.animate(1)
            elif self.round<=5:
                self.animate(0.4)
            elif self.round<=6:
                self.animate(0.2)
            elif self.round>=7:
                self.remove(self.coin_group)



    def animate(self, speed):
        prev_frame = self.current_sprite

        self.current_sprite = (self.current_sprite+speed)%len(self.animation_sprites)

        next_frame = self.current_sprite

        if next_frame<prev_frame:
            self.round+=1


        self.image = self.animation_sprites[int(self.current_sprite)]

        if self.placed:
            self.rect = self.image.get_rect(center=(self.x, self.y))
        else:
            self.rect = self.image.get_rect(center=worldToPixels(self.body.position))

    def catched(self):
        self.y -= 30
        self.catch=True
        self.round = 0
        self.current_sprite = 0



