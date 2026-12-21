import pygame
import random as rng 
import math
CowSize = (42,74)
class Cow() :
    def __init__(self,ScreenWidth,ScreenHeight):
        self.width, self.height = CowSize
        self.SpawnX = rng.randint(0,64)
        self.SpawnY = rng.randint(0,64)
        print(self.SpawnX )
        print(self.SpawnY)
        self.image = pygame.Surface(CowSize, pygame.SRCALPHA)
        self.image.fill((255,255,255))
        self.rect = self.image.get_rect(topleft = (0,0 ))
        self.pos = pygame.math.Vector2(self.SpawnX * 64 ,self.SpawnY *64)
        self.Reached = False
        self.Standstill = False
        self.angle = 0
        self.StandUntil =0
    def DrawCow(self,screen,camera):
         rotated = pygame.transform.rotate(self.image, self.angle)
         center = (self.pos.x + CowSize[0]/2 - camera.offset.x, self.pos.y + CowSize[1]/2 - camera.offset.y)
         screen.blit(rotated, rotated.get_rect(center = center))
    def Move(self):
        if self.Standstill:
            return
        if not self.Reached:
            self.Reached = True
            while True:
                self.WantedPosx = rng.randint(0,64) * 64
                self.WantedPosy = rng.randint(0,64) * 64
                self.WantedPos = pygame.math.Vector2(self.WantedPosx, self.WantedPosy)
                if math.dist(self.WantedPos, self.pos) < 640:
                    break
        self.x = 0
        self.y = 0
        if self.WantedPosx < self.pos.x :
             self.x = -1
        elif self.WantedPosx > self.pos.x :
            self.x = +1
        if self.WantedPosy < self.pos.y :
            self.y = -1
        elif self.WantedPosy > self.pos.y :
           self.y = +1
        if  self.x != 0 or self.y != 0:
            self.pos.x +=  self.x
            self.pos.y += self.y
            self.angle = math.degrees(math.atan2(-self.x, -self.y))
        if self.pos.x == self.WantedPosx and self.pos.y == self.WantedPosy:
            chance = rng.randint(0,2)
            if chance == 1 :
                self.Reached = False
            else :
                self.Standstill = True
                self.StandUntil = pygame.time.get_ticks() + 3000
    def Stand(self):
        if self.Standstill and pygame.time.get_ticks() >= self.StandUntil:
            self.Standstill = False
            self.Reached = False
    def CowUpdate(self, Map):
        old_pos = self.pos.copy()
        self.Move()
        self.Stand()
        if Map.CheckCowTile(self):
            self.pos = old_pos
            self.Standstill = False
            self.Reached = False
        self.rect.topleft = self.pos 

