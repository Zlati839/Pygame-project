import pygame
import random as rng 
import math
CowSize = (42,74)
PigSize = (32,54)
ZombieSize = (32,32)
class Cow() :
    def __init__(self,ScreenWidth,ScreenHeight):
        self.width, self.height = CowSize
        self.SpawnX = rng.randint(0,63)
        self.SpawnY = rng.randint(0,63)
        print(self.SpawnX )
        print(self.SpawnY)
        self.image = pygame.image.load("TileSet/Cow.png").convert_alpha()
        self.Baseimage = pygame.image.load("TileSet/Cow.png").convert_alpha()
        self.imageHighLight = pygame.image.load("TileSet/Highlighted.png").convert_alpha()
        self.rect = self.image.get_rect(topleft = (0,0 ))
        self.pos = pygame.math.Vector2(self.SpawnX * 64 ,self.SpawnY *64)
        self.Reached = False
        self.Standstill = False
        self.angle = 0
        self.StandUntil =0
        self.LastTriggered = 0
        self.WantedPosx = 0
        self.WantedPosy = 0
        self.Concert = "yes"
        self.health = 5
        self.StandUntil = 0
        self.Hitimage = pygame.image.load("TileSet/HitCow.png")
        self.Hitcow = False
        self.HitCowDuration = 100
    def DrawCow(self,screen,camera):
         rotated = pygame.transform.rotate(self.image, self.angle)
         center = (self.pos.x + CowSize[0]/2 - camera.offset.x, self.pos.y + CowSize[1]/2 - camera.offset.y)
         screen.blit(rotated, rotated.get_rect(center = center))
    
    def Move(self,Map):
        if self.Standstill:
            return
        if not self.Reached:
            self.Reached = True
            while True:
                self.WantedPosx = rng.randint(0,63) * 64
                self.WantedPosy = rng.randint(0,63) * 64
                self.WantedPos = pygame.math.Vector2(self.WantedPosx, self.WantedPosy)
                if math.dist(self.WantedPos, self.pos) < 640:
                    break
                if Map.CheckCowTile(self,self.WantedPosx , self.WantedPosy) == "Dont":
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
            chance = rng.randint(0,5)
            if chance == 1 :
                self.Reached = False
            else :
                self.Standstill = True
                self.StandUntil = pygame.time.get_ticks() + 3000
    
    def Stand(self,Map):
        if self.Standstill and pygame.time.get_ticks() >= self.StandUntil:
            chance = rng.randint(0,10)
            if chance == 1 :
                self.EatGrass(Map)
            self.Standstill = False
            self.Reached = False
    
    def CowUpdate(self, Map , Pos):
        self.CheckClose(Pos)
        old_pos = self.pos.copy()
        self.Move(Map)
        self.Stand(Map)
        if Map.CheckCowTile(self,self.WantedPosx , self.WantedPosy):
            self.pos = old_pos
            self.Standstill = False
            self.Reached = False
        self.rect.topleft = self.pos 
    
    def Respawn(self, Map):
     while True:
        self.pos = pygame.math.Vector2(rng.randint(0,63) * 64, rng.randint(0,63) * 64)
        if not Map.CheckCowTile(self ,self.WantedPosx , self.WantedPosy):
            break
     self.Reached = False
     self.Standstill = False
    
    def CheckClose(self,Pos):
        pos = Pos
        dist = pos.distance_squared_to(self.pos)
        if dist < 20000:
            if self.Hitcow and pygame.time.get_ticks() - self.HitCowTimer < self.HitCowDuration:
                self.image = self.Hitimage
            else:
                self.image = self.imageHighLight
        else :
            self.image = self.Baseimage
    
    def HitCow(self, cows, Map):
        for cow in cows[:]:
            if cow.image == cow.imageHighLight:
                cow.health -= 1
                cow.HitCowTimer = pygame.time.get_ticks()
                cow.Hitcow = True
            if cow.health <= 0:
                cows.remove(cow)
                Map.AddItem("Meat", rng.randint(1, 3))

    def EatGrass(self,Map):
        tx = int((self.pos.x + self.width / 2) // 64)
        ty = int((self.pos.y + self.height / 2) // 64)
        tx = max(0, min(Map.Width - 1, tx))
        ty = max(0, min(Map.Height - 1, ty))
        if Map.TileList[ty][tx] in (0, 1, 2, 3):
            Map.TileList[ty][tx] = -20

class Pigs():
    def __init__(self):
     self.width, self.height = PigSize
     self.SpawnX = rng.randint(0,63)
     self.SpawnY = rng.randint(0,63)
     self.image = pygame.image.load("TileSet/Pig.png").convert_alpha()
     self.Baseimage = pygame.image.load("TileSet/Pig.png").convert_alpha()
     self.imageHighLight = pygame.image.load("TileSet/PigHighlighted.png").convert_alpha()
     self.Hitimage = pygame.image.load("TileSet/PigHurt.png")
     self.rect = self.image.get_rect(topleft = (0,0 ))
     self.angle = 0
     self.Reached = False
     self.Standstill = False
     self.HitPig = False
     self.HitCowDuration = 100
     self.Hungry = True
     self.AtPotato = False
     self.pos = pygame.math.Vector2(self.SpawnX * 64 ,self.SpawnY *64)
     self.health = 5
    def DrawPig(self,screen,camera):
             rotated = pygame.transform.rotate(self.image, self.angle)
             center = (self.pos.x + PigSize[0]/2 - camera.offset.x, self.pos.y + PigSize[1]/2 - camera.offset.y)
             screen.blit(rotated, rotated.get_rect(center = center))
    
    def UpdatePigs(self,Map,Pos):
        old_pos = self.pos.copy()
        if self.AtPotato:
            self.EatPotato(Map)
        self.Move(Map)
        self.Stand()
        self.CheckClose(Pos)
        if Map.CheckCowTile(self, int(self.pos.x), int(self.pos.y)):
            self.pos = old_pos
            self.Standstill = False
            self.Reached = False
        if Map.CheckCowTile(self, int(self.pos.x), int(self.pos.y)):
            self.Respawn(Map)

    def Move(self,Map):
            target = None
            if self.Standstill:
                return
            if self.Hungry:
                target = self.FindPotatos(Map)
            if not self.Reached:
                self.Reached = True
                while True:
                    if target is not None :
                        self.WantedPosx, self.WantedPosy = target
                    else:   
                     self.WantedPosx = rng.randint(0,63) * 64
                     self.WantedPosy = rng.randint(0,63) * 64
                    self.WantedPos = pygame.math.Vector2(self.WantedPosx, self.WantedPosy)
                    if math.dist(self.WantedPos, self.pos) < 640:
                        break
                    if Map.CheckCowTile(self,self.WantedPosx , self.WantedPosy) == "Dont":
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
                if target:
                    print("Nuh")
                    self.AtPotato = True
                chance = rng.randint(0,2)
                if chance == 1 :
                    self.Reached = False
                else :
                    self.Standstill = True
                    self.StandUntil = pygame.time.get_ticks() + 3000
        
    def Respawn(self, Map):
        while True:
            self.pos = pygame.math.Vector2(rng.randint(0,63) * 64, rng.randint(0,63) * 64)
            if not Map.CheckCowTile(self, int(self.pos.x), int(self.pos.y)):
                break
        self.Reached = False
        self.Standstill = False

    def Stand(self):
            if self.Standstill and pygame.time.get_ticks() >= self.StandUntil:
                self.Standstill = False
                self.Reached = False

    def CheckClose(self,Pos):
            pos = Pos
            dist = pos.distance_squared_to(self.pos)
            if dist < 20000:
                if self.HitPig and pygame.time.get_ticks() - self.HitPigTimer < self.HitCowDuration:
                    self.image = self.Hitimage
                else:
                    self.image = self.imageHighLight
            else :
                self.image = self.Baseimage
    
    def HitPigs(self, pigs, Map):
            for pig in pigs[:]:
                if pig.image == pig.imageHighLight:
                    pig.health -= 1
                    pig.HitPigTimer = pygame.time.get_ticks()
                    pig.HitPig = True
                if pig.health <= 0:
                    pigs.remove(pig)
                    Map.AddItem("Pork", rng.randint(1, 3))

    def FindPotatos(self,Map,):
        px = int((self.pos.x + self.width / 2) // 64)
        py = int((self.pos.y + self.height / 2) // 64)
        tilepos = None
        distance = None
        radius = 4
        for y in range(max(0, py - radius), min(Map.Height, py + radius + 1)):
            for x in range(max(0, px - radius), min(Map.Width, px + radius + 1)):
                d = math.dist((px, py), (x, y))
                if Map.TileList[y][x] == -14:
                    if distance is None or d < distance:
                        distance = d
                        tilepos = (x*64,y*64) 
        return tilepos

    def EatPotato(self, Map):
        px = int((self.pos.x + self.width / 2) // 64)
        py = int((self.pos.y + self.height / 2) // 64)

        if not self.Hungry and pygame.time.get_ticks() >= self.HungryAt:
            self.Hungry = True

        if self.Hungry and Map.TileList[py][px] == -14:
            Map.TileList[py][px] = -10      
            self.Hungry = False
            self.HungryAt = pygame.time.get_ticks() + 30000

class Zombies():
    def __init__(self):
     self.width, self.height = ZombieSize
     self.SpawnX = rng.randint(0,63)
     self.SpawnY = rng.randint(0,63)
     self.image = pygame.image.load("TileSet/Zombie.png").convert_alpha()
     self.Baseimage = pygame.image.load("TileSet/Zombie.png").convert_alpha()
     self.imageHighLight = pygame.image.load("TileSet/ZombieSelected.png").convert_alpha()
     self.Hitimage = pygame.image.load("TileSet/ZombieHurt.png")
     self.rect = self.image.get_rect(topleft = (0,0 ))
     self.angle = 0
     self.Standstill = False
     self.HitZombiess = False
     self.HitDuration = 100
     self.Reached = False
     self.pos = pygame.math.Vector2(self.SpawnX * 64 ,self.SpawnY *64)
     self.health = 7

    def ZombieDisplay(self,screen,camera):
                  rotated = pygame.transform.rotate(self.image, self.angle)
                  center = (self.pos.x + ZombieSize[0]/2 - camera.offset.x, self.pos.y + PigSize[1]/2 - camera.offset.y)
                  screen.blit(rotated, rotated.get_rect(center = center))
    def UpdateZombie(self,Map,Pos,Player,health):
             old_pos = self.pos.copy()
             self.Move(Map,Pos)
             self.Stand()
             self.CheckClose(Pos)
             self.HitPlayer(Player,health)
             if Map.CheckCowTile(self, int(self.pos.x), int(self.pos.y)):
                 self.pos = old_pos
                 self.Standstill = False
                 self.Reached = False

    def Move(self,Map,Player):
                 target = None
                 speed = 0
                 if self.FindPlayerPos(Player):
                     target = self.FindPlayerPos(Player)
                 if self.Standstill and not target:
                     return
                 if target:                      
                    speed = 2
                    self.Standstill = False
                    self.Reached = False
                    self.WantedPosx = target[0]
                    self.WantedPosy = target[1]
                 else :
                     speed = 1 
                     if not self.Reached:
                         self.Reached = True
                         while True: 
                          self.WantedPosx = rng.randint(0,63) * 64
                          self.WantedPosy = rng.randint(0,63) * 64
                          self.WantedPos = pygame.math.Vector2(self.WantedPosx, self.WantedPosy)
                          if math.dist(self.WantedPos, self.pos) < 640:
                             break
                          if Map.CheckCowTile(self,self.WantedPosx , self.WantedPosy) == "Dont":
                             break
                 self.x = 0
                 self.y = 0
                 if self.WantedPosx < self.pos.x :
                      self.x = -speed
                 elif self.WantedPosx > self.pos.x :
                     self.x = +speed
                 if self.WantedPosy < self.pos.y :
                     self.y = -speed
                 elif self.WantedPosy > self.pos.y :
                    self.y = +speed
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
   
    def CheckClose(self,Pos):
                pos = Pos
                dist = pos.distance_squared_to(self.pos)
                if dist < 20000:
                    if self.HitZombiess and pygame.time.get_ticks() - self.HitZombieTimer < self.HitDuration:
                        self.image = self.Hitimage
                    else:
                        self.image = self.imageHighLight
                else :
                    self.image = self.Baseimage
    def HitZombies(self, zombies, Map):
                for z in zombies[:]:
                    if z.image == z.imageHighLight:
                        z.health -= 1
                        z.HitZombieTimer = pygame.time.get_ticks()
                        z.HitZombiess = True
                    if z.health <= 0:
                        zombies.remove(z)
                        Map.AddItem("ZombieFlesh", rng.randint(1, 3))

    def Respawn(self, Map):
            while True:
                self.pos = pygame.math.Vector2(rng.randint(0,63) * 64, rng.randint(0,63) * 64)
                if not Map.CheckCowTile(self, int(self.pos.x), int(self.pos.y)):
                    break
            self.Reached = False
            self.Standstill = False
    def FindPlayerPos(self,Player):
        px = int(self.pos.x + self.width / 2) 
        py = int(self.pos.y + self.height / 2) 
        zombiepos = (px,py)
        playerpos = Player
        direction = playerpos - zombiepos
        distance = direction.length()
        if 0 < distance < 1000:
            return playerpos
    def HitPlayer(self,Player,health):
        self.rect.topleft = (self.pos.x, self.pos.y)  
        if Player.rect.colliderect(self.rect):
            health.TakeDamage(10)

        