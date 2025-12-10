import pygame
from settings import *
from Champ import Champ

class Game():
    def __init__(self, player, coin_group,main_group, particles_group, world):
        self.pieces = 0
        self.lives = 5
        self.score =0

        self.world = world

        self.frame_count = 0
        self.round_time = 0

        self.player = player
        self.coin_group = coin_group
        self.main_group = main_group
        self.particles_group = particles_group

        self.display_surface = pygame.display.get_surface()

        self.font = pygame.font.Font("Super Trend.ttf", 34)

        self.coins_id = []

        self.to_create = []
        self.to_delete = []


    def update(self):
        self.frame_count +=1
        if self.frame_count==60:
            self.round_time+=1
            self.frame_count=0

        self.check_collisions()

        for champ in self.to_create:
            if champ[0]=="block":
                champ[1].deblock(champ[1].x, champ[1].y, self.coin_group, self.particles_group)
                print(champ[1].x)
                print(champ[1].y)
                print("\n")
                self.to_create.remove(champ)

            elif champ[0]=="player":
                if champ[2]<1 and champ[1].little:
                    self.to_create.remove(champ)
                elif (champ[2]<1 and not champ[1].little):
                    champ[1].up_size(champ[2], self.world)
                    champ[1].little = True
                    self.to_create.remove(champ)
                elif champ[2]>1:
                    champ[1].up_size(champ[2], self.world)
                    self.to_create.remove(champ)

        for champ in self.to_delete:
            if champ[0]=="champ":
                self.world.DestroyBody(champ[1].body)
                self.to_delete.remove(champ)


    def draw(self):

        WHITE = (255, 255, 255)

        round_time_text = self.font.render("Time : "+str(self.round_time), True, WHITE)
        round_time_rect = round_time_text.get_rect(center = (WIDTH-100, 0))
        round_time_rect.top = 5

        score_text = self.font.render("Score : "+str(self.score), True, WHITE)
        score_rect = score_text.get_rect()
        score_rect.top=5
        score_rect.right =WIDTH -200

        lives_text = self.font.render("Lives : "+str(self.lives), True, WHITE)
        lives_rect = lives_text.get_rect()
        lives_rect.topleft=(5, 5)

        pieces_text = self.font.render("Pieces : "+str(self.pieces), True, WHITE)
        pieces_rect = pieces_text.get_rect()
        pieces_rect.top = lives_rect.bottom+5
        pieces_rect.left = 5


        self.display_surface.blit(score_text, score_rect)
        self.display_surface.blit(round_time_text, round_time_rect)
        self.display_surface.blit(lives_text, lives_rect)
        self.display_surface.blit(pieces_text, pieces_rect)

    def check_collisions(self):

        collided_coin = pygame.sprite.spritecollideany(self.player, self.coin_group)



        if collided_coin:

            if collided_coin.coin_id not in self.coins_id:
                collided_coin.catched()
                self.pieces+=1
                self.coins_id.append(collided_coin.coin_id)

