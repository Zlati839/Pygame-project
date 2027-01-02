#Main issues

#enemies 
  
#Add an actual player sprite 


import pygame
from sys import exit
import math
from Generate import Generate
import Camera as Cameraa
import asyncio
from Animals import Cow
from Animals import Pigs
from Animals import Zombies
import random as rng
pygame.init()
pygame.display.set_caption("Photo puzzel")
screen = pygame.display.set_mode((0, 0), pygame.FULLSCREEN)
Game = True

#Window
ScreenWidth = screen.get_width()
ScreenHeight = screen.get_height()
LoadLock = False
Brightness = pygame.Surface((ScreenWidth, ScreenHeight), pygame.SRCALPHA)
Bright = 0
Sleeper = pygame.Surface((ScreenWidth, ScreenHeight), pygame.SRCALPHA)

#Gui Variables
Building = False    
Inventoring = False
DraggingForward = False
Started = True
WoodMode = False
StoneMode = False
Utility = False
LockWater = False
Booking = False
Settings = False
Paused = False
HasTourch = False
Sleep = False
Anim = 0
#Player size and clock
PlayerSize = (40, 40)
clock = pygame.time.Clock()
Playing = False
Crafting = False
Green = False
Blue = False
Yellow = True
Red = False
Cooking = False
inventoryFull = False
FilledBucket = False
Lost = False
FarmCrafting = False
Mapping = False
HasMap = False
Menuing = False


class Player():
    def __init__(self , x, y):
        super().__init__()
        self.CurrentColor = (255,255,0)
        self.sprint = 2.5
        self.speed = 0
        self.SpawnX = x
        self.SpawnY = y
        self.lock = False
        self.OnFloor = False
        self.width, self.height = PlayerSize
        self.velocity_x = 0
        self.velocity_y = 0
        self.image = pygame.Surface(PlayerSize)
        self.image.fill(self.CurrentColor)
        self.rect = self.image.get_rect(topleft = (self.SpawnX,self.SpawnY))
        self.pos = pygame.math.Vector2(ScreenWidth / 2, ScreenHeight / 2)
        self.Tired = False
    def UserInput(self):
        self.velocity_x = 0
        self.velocity_y = 0
        if Map.CheckTile(player) == "Water":
            player.speed = 2
            self.sprint = 4
        else:
            self.sprint = 10
            self.speed = 7
        key = pygame.key.get_pressed()
        if key[pygame.K_LSHIFT] and not self.Tired:
            self.speed = self.sprint
        if key[pygame.K_w]:            
            self.velocity_y = -self.speed
            if stanima_bar.Stanima > 1 and self.speed == self.sprint: 
             stanima_bar.Stanima -= 0.5
        if key[pygame.K_s]:
            if stanima_bar.Stanima > 1 and self.speed == self.sprint: 
                         stanima_bar.Stanima -= 0.5
            self.velocity_y = self.speed
        if key[pygame.K_d]:
            if stanima_bar.Stanima > 1 and self.speed == self.sprint: 
                         stanima_bar.Stanima -= 0.5
            self.velocity_x = self.speed
        if key[pygame.K_a]:
            if stanima_bar.Stanima > 1 and self.speed == self.sprint : 
                         stanima_bar.Stanima -= 0.5
            self.velocity_x = -self.speed
        if self.velocity_x != 0 and self.velocity_y != 0:
            self.velocity_x *= math.sqrt(2)/2
            self.velocity_y *= math.sqrt(2)/2
    def UpdatePos(self):
        dt = min(clock.tick(60), 50) * 0.06
        old_pos = self.pos.copy()
        self.rect.topleft = self.pos
        self.pos.x += self.velocity_x * dt
        self.pos.y += self.velocity_y * dt
        self.pos.x = max(0, min(self.pos.x, Map.Map_Width - self.width))
        self.pos.y = max(0, min(self.pos.y, Map.Map_Height - self.height))    
        if Map.CheckTile(player) in  ("Tree","Wall","Stone","Chest","Camp","Table","Iron","Bed","FarmBench","Furnace","Map"):
            if Map.CheckTile(player) == "Camp":
                health_bar.TakeDamage(10)
            self.pos = old_pos
            self.rect.topleft = self.pos
    def PlayerRespawn(self):
        self.pos.x = self.SpawnX
        self.pos.y = self.SpawnY
        Map.Inventory.clear()
    def UpdatePlayer(self):
        global Lost
        if health_bar.hp  <= 0 :
            Lost = True
        hunger_bar.Hunger -= 0.005
        if hunger_bar.Hunger <= 0 :
            health_bar.hp -= 0.3
        if self.speed != self.sprint and stanima_bar.Stanima < stanima_bar.Max:
            stanima_bar.Stanima += 0.2
            hunger_bar.Hunger -= 0.02
        if stanima_bar.Stanima <= 1:
            self.Tired = True
        if stanima_bar.Stanima >= stanima_bar.Max:
            self.Tired = False
        self.image.fill(self.CurrentColor)
        self.UserInput()
        self.UpdatePos()

class Inventory():
     def __init__(self):
        #Images 
        self.Flesh = pygame.image.load("TileSet/Flesh.png").convert_alpha() 
        self.Map = pygame.image.load("TileSet/Map.png").convert_alpha()
        self.Papper = pygame.image.load("TileSet/Papper.png").convert_alpha()
        self.MappingBackground = pygame.image.load("TileSet/MappingMenuBase.png").convert_alpha()
        self.Bread = pygame.image.load("TileSet/Bread.png").convert_alpha()
        self.Hay = pygame.image.load("TileSet/Hay.png").convert_alpha()
        self.Pork = pygame.image.load("TileSet/Pork.png").convert_alpha()
        self.CookedPork = pygame.image.load("TileSet/CookedPork.png").convert_alpha()
        self.BackedPotato = pygame.image.load("TileSet/BackedPotato.png").convert_alpha()
        self.Potato = pygame.image.load("TileSet/Potato.png").convert_alpha()
        self.PotatoSeeds = pygame.image.load("TileSet/PotatoSeeds.png").convert_alpha()
        self.HaySeeds = pygame.image.load("TileSet/HaySeeds.png").convert_alpha()
        self.Hoe = pygame.image.load("TileSet/Hoe.png").convert_alpha()
        self.CraftButtonFarmer = pygame.image.load("TileSet/CraftButtonFarmer.png").convert_alpha()
        self.FarmerBg = pygame.image.load("TileSet/FarmerBenchBg.png").convert_alpha()
        self.Bcuket = pygame.image.load("TileSet/BucketEmpty.png").convert_alpha()
        self.BcuketFull = pygame.image.load("TileSet/BucketFull.png").convert_alpha()
        self.FurnaceBase = pygame.image.load("TileSet/FurnaceBase.png").convert_alpha()
        self.CraftBase = pygame.image.load("TileSet/CraftingMenuBase.png").convert_alpha()
        self.CraftButton = pygame.image.load("TileSet/CraftButton.png").convert_alpha()
        self.WoodGui = pygame.image.load("TileSet/WoodGui.png").convert_alpha()
        self.StoneGui = pygame.image.load("TileSet/StoneGui.png").convert_alpha()
        self.UtilityGui = pygame.image.load("TileSet/Utility_gui.png").convert_alpha()
        self.Builder = pygame.image.load("TileSet/Building.png").convert_alpha()
        self.BackPack = pygame.image.load("TileSet/BakcPack.png").convert_alpha()
        self.Inventory = pygame.image.load("TileSet/Inventory.png").convert_alpha()
        self.BuildGui = pygame.image.load("TileSet/BuildingGui.png").convert_alpha()
        self.Seeds = pygame.image.load("TileSet/Seeds.png").convert_alpha()
        self.Wood = pygame.image.load("TileSet/Wood.png").convert_alpha()
        self.Stone = pygame.image.load("TileSet/Stone.png").convert_alpha()
        self.WoodMode = pygame.image.load("TileSet/WoodMode.png").convert_alpha()
        self.StoneMode = pygame.image.load("TileSet/StoneMode.png").convert_alpha()
        self.UtilityMode = pygame.image.load("TileSet/Chest.png").convert_alpha()
        self.RemoveMode = pygame.image.load("TileSet/Removal_Mode.png").convert_alpha()
        self.IronBar = pygame.image.load("TileSet/IronBar.png").convert_alpha()
        self.Clock = pygame.image.load("TileSet/Clock.png").convert_alpha()
        self.RawMeat = pygame.image.load("TileSet/RawMeat.png").convert_alpha()
        self.CookedMeat = pygame.image.load("TileSet/CookedMeat.png").convert_alpha()
        # Rects and Placement cords
        self.rectBackPack = self.BackPack.get_rect(topleft = (0,20))
        self.rectBuilding = self.Builder.get_rect(topleft=(self.rectBackPack.x + self.Builder.get_width(),self.rectBackPack.y))
        self.rectInvetory = self.Inventory.get_rect(topleft=(self.rectBackPack.x - self.Inventory.get_width(),self.rectBackPack.y))
        self.rectGui = self.BuildGui.get_rect(topleft=(self.rectInvetory.x - self.BuildGui.get_width(),self.rectBackPack.y))
        self.Limit = self.Inventory.get_width()                       
        self.LimitBuild = self.Limit + self.BuildGui.get_width()

        #Inventory Slots and BUild slots
        self.ClearImage = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot1 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot2 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot3 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot4 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot5 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot6 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.InventorySlot7 = pygame.Surface((int(self.Inventory.get_width() / 1.2), int(self.Inventory.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot1 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot2 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot3 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot4 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot5 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot6 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.BuildSlot7 = pygame.Surface((int(self.BuildGui.get_width() / 1.2), int(self.BuildGui.get_height() / 8.5)),pygame.SRCALPHA)
        self.DisplaySlotWood = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotIron = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotStone = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotWoodFarm = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotIronFarm = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotSeedFarm = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotHayMap = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        self.DisplaySlotPapperMap = pygame.Surface((self.CraftButton.get_width(),self.CraftButton.get_height()),pygame.SRCALPHA)
        #Placement cords that need to be here
        self.xSlot  = (self.Inventory.get_width() - self.InventorySlot1.get_width()) / 2
        self.YDistance  = (self.Inventory.get_height() -  self.InventorySlot1.get_height()*7 ) / 8
        self.GuiBuildsX = (ScreenWidth - self.WoodGui.get_width()) / 2
        self.GuiBuildsY = ScreenHeight - self.WoodGui.get_height() - 20 
        self.YDistanceBuild  = (self.BuildGui.get_height() -  self.BuildSlot1.get_height()*7 ) / 8
        self.xSlotBuild  = (self.BuildGui.get_width() - self.BuildSlot1.get_width()) / 2
        self.SeedX = (self.InventorySlot1.get_width() - self.Seeds.get_width())/2 
        self.CraftX = ScreenWidth - self.CraftBase.get_width()*2
        self.CraftY = self.CraftBase.get_height() // 9
        self.FarmX = ScreenWidth - self.CraftBase.get_width()*2
        self.FarmY = self.CraftBase.get_height() // 9
        self.FurnaceX = ScreenWidth - self.FurnaceBase.get_width()*2
        self.FurnaceY = self.FurnaceBase.get_height() // 9
        self.FarmerX = ScreenWidth - self.FurnaceBase.get_width()*2
        self.FarmerY = self.FurnaceBase.get_height() // 9
        self.MappingX = ScreenWidth - self.FurnaceBase.get_width()*2
        self.MappingY = self.FurnaceBase.get_height() // 9
        self.CraftButtonRect = self.CraftButton.get_rect(topleft = (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width()* 0.5))
        self.CraftButtonFarmRect = self.CraftButton.get_rect(topleft = (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width()* 0.5))
        self.Pickaxe = pygame.image.load("TileSet/Pickaxe.png").convert_alpha()
        self.Axe = pygame.image.load("TileSet/Axe.png").convert_alpha()
        self.Tourch = pygame.image.load("TileSet/Tourch.png").convert_alpha()
        self.Iron = pygame.image.load("TileSet/IronIngot.png").convert_alpha()
        self.CraftSlot1 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftSlot2 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftSlot3 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftSlot4 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftSlot5 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftThing = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftThingFarmer = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.CraftThingMap = pygame.Surface((int(self.CraftBase.get_width() / 5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.FarmSlot1 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.FarmSlot2 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.FarmSlot3 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.FarmSlot4 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.FarmSlot5 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.MapSlot1 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.MapSlot2 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.MapSlot3 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.MapSlot4 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.MapSlot5 = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        
        self.FurnaceMaterial = pygame.Surface((int(self.CraftBase.get_width() / 5), int(self.CraftBase.get_height() / 5)),pygame.SRCALPHA)
        self.FurnaceFuel = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.FurnaceProduct = pygame.Surface((int(self.CraftBase.get_width() / 5.5), int(self.CraftBase.get_height() / 5.5)),pygame.SRCALPHA)
        self.SlotMaterial = {}
        self.Materialx = self.FurnaceX + self.FurnaceBase.get_width() / 8
        self.Materialy = self.FurnaceY + self.FurnaceMaterial.get_height() - self.FurnaceMaterial.get_height() / 25
        self.Fuelx = self.FurnaceX + self.FurnaceBase.get_width() / 2.5
        self.Fuely = self.FurnaceY + self.FurnaceMaterial.get_height() * 3.8
        self.Productx = self.FurnaceX + self.FurnaceBase.get_width() / 1.55
        self.Producty = self.FurnaceY + self.FurnaceMaterial.get_height() - self.FurnaceMaterial.get_height() / 25
        self.FurnaceProductRect = self.FurnaceProduct.get_rect(topleft = (self.Productx ,self.Producty))
        self.FurnaceFuelRect = self.FurnaceFuel.get_rect(topleft = (self.Fuelx ,self.Fuely))
        self.FurnaceMaterialRect = self.FurnaceMaterial.get_rect(topleft = (self.Materialx ,self.Materialy)) 
     def DragForward(self, rect, target, Start, targetBuild):
        if Building:
            destination = targetBuild
        elif DraggingForward:
            destination = target
        else:
            destination = Start
        if rect.x < destination:
            rect.x = min(rect.x + 7, destination)
        elif rect.x > destination:
            rect.x = max(rect.x - 7, destination)
        self.rectInvetory.topleft = (rect.x - self.Inventory.get_width(),rect.y)
        self.rectBuilding.topleft = (rect.x + self.Builder.get_width(),rect.y)
        self.rectGui.topleft = (self.rectInvetory.x - self.BuildGui.get_width(),rect.y)
    
     def DisplayDetails(self):
         global WoodMode,StoneMode
         if WoodMode:
             screen.blit(self.WoodGui , (self.GuiBuildsX ,self.GuiBuildsY )) 
         if StoneMode:
             screen.blit(self.StoneGui , (self.GuiBuildsX ,self.GuiBuildsY )) 
         if Utility:
             screen.blit(self.UtilityGui , (self.GuiBuildsX ,self.GuiBuildsY ))
    
     def UpdateInventory(self):
         count = len(Map.Inventory)
         items = list(Map.Inventory.items())
         self.SlotMaterial.clear() 
         self.rectInvetory.topleft = (self.rectBackPack.x - self.Inventory.get_width(),self.rectBackPack.y)
         self.rectBuilding.topleft = (self.rectBackPack.x + self.Builder.get_width(),self.rectBackPack.y)
         self.rectGui.topleft = (self.rectInvetory.x - self.BuildGui.get_width(),self.rectBackPack.y)
         if count >= 7 :
             global inventoryFull
             inventoryFull = True
         else :
             inventoryFull = False
         for i in range(7):
            slot = getattr(self, f"InventorySlot{i+1}")
            slot.fill((0, 0, 0, 0))
            if i < len(items):
                self.SlotMaterial[i] = items[i][0]
                if items[i][0] == "seed":
                    draw_text(f"{Map.Inventory.get('seed', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Seeds, (10, 10))
                elif items[i][0] == "Wood":
                    draw_text(f"{Map.Inventory.get('Wood', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Wood, (10, 10))
                elif items[i][0] == "Stone":
                    draw_text(f"{Map.Inventory.get('Stone', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Stone, (10, 10))
                elif items[i][0] == "Pickaxe":
                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Pickaxe, (0, 0))
                elif items[i][0] == "Axe":
                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Axe, (10, 10))
                elif items[i][0] == "Tourch":
                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Tourch, (10, 10))
                elif items[i][0] == "Iron":
                    draw_text(f"{Map.Inventory.get('Iron', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Iron, (10, 10))
                elif items[i][0] == "Clock":
                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Clock, (10, 10))
                elif items[i][0] == "IronIngot":
                    draw_text(f"{Map.Inventory.get('IronIngot', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.IronBar, (10, 10))
                elif items[i][0] == "Bucket":
                    global FilledBucket
                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    if FilledBucket :
                        slot.blit(self.BcuketFull, (10, 10))
                    else:
                        slot.blit(self.Bcuket, (10, 10))
                elif items[i][0] == "Pork":
                    draw_text(f"{Map.Inventory.get('Pork', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Pork, (10, 10))
                elif items[i][0] == "Hoe":
                                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                                    slot = getattr(self, f"InventorySlot{i+1}")
                                    slot.blit(self.Hoe, (10, 10))
                elif items[i][0] == "PotatoSeeds":
                    draw_text(f"{Map.Inventory.get('PotatoSeeds', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.PotatoSeeds, (10, 10))
                elif items[i][0] == "Meat":
                    draw_text(f"{Map.Inventory.get('Meat', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.RawMeat, (10, 10))
                elif items[i][0] == "CookedMeat":
                    draw_text(f"{Map.Inventory.get('CookedMeat', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.CookedMeat, (10, 10))
                elif items[i][0] == "Potato":
                    draw_text(f"{Map.Inventory.get('Potato', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Potato, (10, 10))
                elif items[i][0] == "BackedPotato":
                    draw_text(f"{Map.Inventory.get('BackedPotato', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.BackedPotato, (10, 10))
                elif items[i][0] == "CookedPork":
                    draw_text(f"{Map.Inventory.get('CookedPork', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.CookedPork, (10, 10))
                elif items[i][0] == "HaySeeds":
                    draw_text(f"{Map.Inventory.get('HaySeeds', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.HaySeeds, (10, 10))
                elif items[i][0] == "Hay":
                    draw_text(f"{Map.Inventory.get('Hay', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Hay, (10, 10))
                elif items[i][0] == "Bread":
                    draw_text(f"{Map.Inventory.get('Bread', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Bread, (10, 10))
                elif items[i][0] == "Papper":
                    draw_text(f"{Map.Inventory.get('Papper', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Papper, (10, 10))
                elif items[i][0] == "Map":
                    draw_text(f"1", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Map, (10, 10))
                elif items[i][0] == "ZombieFlesh":
                    draw_text(f"{Map.Inventory.get('ZombieFlesh', 0)}", tutorial_font, (255, 255, 255), -1, -1 , slot)
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.blit(self.Flesh, (10, 10))
                else:
                    slot = getattr(self, f"InventorySlot{i+1}")
                    slot.fill((0, 0, 0, 0))
    
     def DebugInventoryPositions(self):
         for i in range(7):
            x = self.rectInvetory.x + self.xSlot
            y = self.rectInvetory.y + self.YDistance + i * (self.InventorySlot1.get_height() + self.YDistance)
            setattr(self, f"InventorySlotPos{i+1}", (x, y))
            screen.blit(getattr(self, f"InventorySlot{i+1}"), (x, y))
    
     def DebugBuildPositions(self):
                   for i in range(7):
                      x = self.rectGui.x + self.xSlotBuild
                      y = self.rectGui.y + self.YDistanceBuild + i * (self.BuildSlot1.get_height() + self.YDistanceBuild)
                      setattr(self, f"BuildSlotPos{i+1}", (x, y))
                      slot = getattr(self, f"BuildSlot{i+1}")
                      slot.fill((0, 0, 0, 0))
                      if i == 0: 
                          slot.blit(self.WoodMode,(0,0))
                      if i == 1:
                          slot.blit(self.StoneMode,(0,0))
                      if i == 2:
                          slot.blit(self.UtilityMode,(10,0))
                      if i == 6 :
                          slot.blit(self.RemoveMode,(0,0))
                      screen.blit(slot, (x, y))
    
     def DisplayCraft(self):
        self.CraftThing.fill((0, 0, 0, 0))
        self.DisplaySlotWood.fill((0, 0, 0, 0))
        self.DisplaySlotStone.fill((0, 0, 0, 0))
        self.DisplaySlotIron.fill((0,0,0,0))
        recipe = Map.CurrentRecipie
        wood_required = recipe.get("Wood", 0)
        Stone_required = recipe.get("Stone", 0)
        Iron_required = recipe.get("IronIngot", 0)
        screen.blit(self.CraftBase, (self.CraftX, self.CraftY))
        screen.blit(self.CraftButton, self.CraftButtonRect)
        matXWood = self.DisplaySlotWood.get_width()/2 - self.Wood.get_width()
        numbermatWoodX = matXWood + matXWood + matXWood /1.3
        self.DisplaySlotWood.blit(self.Wood,(matXWood,0))
        self.DisplaySlotStone.blit(self.Stone,(matXWood,0)) 
        self.DisplaySlotIron.blit(self.IronBar,(matXWood,0)) 
        currentColorWood = (255, 255, 255)
        currentColorStone = (255, 255, 255)
        currentColorSteel = (255, 255, 255)
        if Map.Inventory.get('Wood', 0) >= wood_required:
            currentColorWood = (0, 255, 0)
        if Map.Inventory.get('Stone', 0) >= Stone_required:
                currentColorStone = (0, 255, 0)
        if Map.Inventory.get('IronIngot', 0) >= Iron_required:
                        currentColorSteel = (0, 255, 0)
        if recipe:
            draw_text(f"{Map.Inventory.get('Wood', 0)}/{wood_required}",tutorial_font,currentColorWood,numbermatWoodX , self.DisplaySlotWood.get_height()/3 ,self.DisplaySlotWood)
            draw_text(f"{Map.Inventory.get('Stone', 0)}/{Stone_required}",tutorial_font,currentColorStone,numbermatWoodX , self.DisplaySlotWood.get_height()/3 ,self.DisplaySlotStone)
            draw_text(f"{Map.Inventory.get('IronIngot', 0)}/{Iron_required}",tutorial_font,currentColorSteel,numbermatWoodX , self.DisplaySlotWood.get_height()/3,self.DisplaySlotIron)

        if Map.recipieId == 1:
            self.CraftThing.blit(self.Pickaxe,(0,0))
        elif Map.recipieId == 2:
            self.CraftThing.blit(self.Axe,(0,0))
        elif Map.recipieId == 3:
            self.CraftThing.blit(self.Tourch,(0,0))
        elif Map.recipieId == 4:
            self.CraftThing.blit(self.Clock,(0,0))
        elif Map.recipieId == 5:
            self.CraftThing.blit(self.Bcuket,(0,0))
        for i in range(5):
            currentImage = None
            slot = getattr(self, f"CraftSlot{i+1}")
            if i == 0 :
                currentImage = self.Pickaxe
            if i == 1 :
                currentImage = self.Axe 
            if i == 2 :
                currentImage = self.Tourch
            if i == 3:
                currentImage = self.Clock
            if i == 4 : 
                currentImage = self.Bcuket
            x = self.CraftX + 1
            y = self.CraftY + i * (slot.get_height() + 10)
            self.CraftSlotPos = getattr(self, "CraftSlotPos", {})
            self.CraftSlotPos[i] = (x, y)
            if currentImage != None :
                slot.blit(currentImage , (10,10))
            screen.blit(slot, ( x  , y))
        screen.blit(self.CraftThing, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 0.85 ,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 2  ))
        if Map.recipieId in (1,2,3):
             screen.blit(self.DisplaySlotWood, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.5))
             screen.blit(self.DisplaySlotStone, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.1 ))
        elif Map.recipieId == 5:
            screen.blit(self.DisplaySlotIron, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.5))
            screen.blit(self.DisplaySlotStone, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.1 ))
        else:
            screen.blit(self.DisplaySlotIron, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.15,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 1.5))
    
     def Craft(self):
        recipe = Map.CurrentRecipie
        wood_required = recipe.get("Wood", 0)
        Stone_required = recipe.get("Stone", 0)
        if Map.Inventory.get('Wood', 0) >= wood_required and Map.Inventory.get('Stone', 0) >= Stone_required and not inventoryFull:
            if Map.recipieId == 1 and not Map.HasItem("Pickaxe") :
                Map.AddItem("Pickaxe")
                Map.RemoveItem("Wood",25)
                Map.RemoveItem("Stone",30)
            if Map.recipieId == 2 and not Map.HasItem("Axe") :
                Map.AddItem("Axe")
                Map.RemoveItem("Wood",25)
                Map.RemoveItem("Stone",25)
            if Map.recipieId == 3 and not Map.HasItem("Tourch") :
                Map.AddItem("Tourch")
                Map.RemoveItem("Wood",10)
                Map.RemoveItem("Stone",3)
            if Map.recipieId == 4 and not Map.HasItem("Clock") :
                Map.AddItem("Clock")
                Map.RemoveItem("IronIngot",20)
            if Map.recipieId == 5 and not Map.HasItem("Bucket") :
                Map.AddItem("Bucket")
                Map.RemoveItem("IronIngot",30)
                Map.RemoveItem("Stone",10)
   
     def DisplayFurncae(self):
         self.FurnaceFuel.fill((0,0,0,0))
         self.FurnaceMaterial.fill((0,0,0,0))
         self.FurnaceProduct.fill((0,0,0,0))
         for material, amount in Map.FurnaceMaterial.items():
            if material == "Iron":
                 draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceMaterial)
                 self.FurnaceMaterial.blit(self.Iron, (10, 10))
            if material == "Meat":
                 draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceMaterial)
                 self.FurnaceMaterial.blit(self.RawMeat, (10, 10))
            if material == "Potato":
                 draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceMaterial)
                 self.FurnaceMaterial.blit(self.Potato, (10, 10))
            if material == "Pork":
                 draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceMaterial)
                 self.FurnaceMaterial.blit(self.Pork, (10, 10))
            if material == "Hay":
                 draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceMaterial)
                 self.FurnaceMaterial.blit(self.Hay, (10, 10))
         
         for material, amount in Map.FurnaceFuel.items():
            if material == "Wood":
                draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceFuel)
                self.FurnaceFuel.blit(self.Wood, (10, 10))
         
         for material, amount in Map.FurnaceProduct.items():
            if material == "IronIngot":
                draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceProduct)
                self.FurnaceProduct.blit(self.IronBar, (10, 10))
            if material == "CookedMeat":
                draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceProduct)
                self.FurnaceProduct.blit(self.CookedMeat, (10, 10))
            if material == "BackedPotato":
                draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceProduct)
                self.FurnaceProduct.blit(self.BackedPotato, (10, 10))
            if material == "CookedPork":
                draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceProduct)
                self.FurnaceProduct.blit(self.CookedPork, (10, 10))
            if material == "Bread":
                draw_text(f"{amount}", tutorial_font, (0, 0, 0), 2, 2, self.FurnaceProduct)
                self.FurnaceProduct.blit(self.Bread, (10, 10))
         screen.blit(self.FurnaceBase , (self.FurnaceX , self.FurnaceY))
         screen.blit(self.FurnaceMaterial, self.FurnaceMaterialRect)
         screen.blit(self.FurnaceFuel, self.FurnaceFuelRect)
         screen.blit(self.FurnaceProduct, self.FurnaceProductRect)
   
     def DisplayFarmerCraft(self):
         self.CraftThingFarmer.fill((0, 0, 0, 0))
         self.DisplaySlotIronFarm.fill((0,0,0,0))
         self.DisplaySlotSeedFarm.fill((0,0,0,0))
         self.DisplaySlotWoodFarm.fill((0,0,0,0))
         
         recipe = Map.CurrentRecipieFarm
         
         screen.blit(self.FarmerBg, (self.FarmerX, self.FarmerY))
         screen.blit(self.CraftButton, self.CraftButtonFarmRect)
         
         wood_required = recipe.get("Wood", 0)
         Iron_required = recipe.get("IronIngot", 0)
         Seeds_required = recipe.get("seed", 0)
         
         matXWood = self.DisplaySlotWoodFarm.get_width()/2 - self.Wood.get_width()
         numbermatWoodX = matXWood + matXWood + matXWood /1.3
         
         currentColorWood = (255, 255, 255)
         currentColorSteel = (255, 255, 255)
         currentColorSeed = (255, 255, 255)
         
         if Map.recipieFarmId == 1 :
            self.DisplaySlotIronFarm.blit(self.IronBar,(matXWood,0)) 
            self.DisplaySlotWoodFarm.blit(self.Wood,(matXWood,0))
         elif Map.recipieFarmId == 2 or Map.recipieFarmId == 3 :
             self.DisplaySlotSeedFarm.blit(self.Seeds,(matXWood,0)) 
        
         if Map.recipieFarmId == 1:
                self.CraftThingFarmer.blit(self.Hoe,(0,0))
         elif Map.recipieFarmId == 2:   
                self.CraftThingFarmer.blit(self.PotatoSeeds,(0,0))
         elif Map.recipieFarmId == 3:
                self.CraftThingFarmer.blit(self.HaySeeds,(0,0))
         elif Map.recipieFarmId == 4:
                self.CraftThingFarmer.blit(self.Hoe,(0,0))
         elif Map.recipieFarmId == 5:
                self.CraftThingFarmer.blit(self.Hoe,(0,0))
         
         if Map.Inventory.get('Wood', 0) >= wood_required:
             currentColorWood = (0, 255, 0) 
         if Map.Inventory.get('IronIngot', 0) >= Iron_required:
             currentColorSteel = (0, 255, 0)
         if Map.Inventory.get('seed', 0) >= Seeds_required:
             currentColorSeed = (0, 255, 0)
         
         if recipe:
             if Map.recipieFarmId == 1 :
                draw_text(f"{Map.Inventory.get('Wood', 0)}/{wood_required}",tutorial_font,currentColorWood,numbermatWoodX , self.DisplaySlotWood.get_height()/3 ,self.DisplaySlotWoodFarm)
                draw_text(f"{Map.Inventory.get('IronIngot', 0)}/{Iron_required}",tutorial_font,currentColorSteel,numbermatWoodX , self.DisplaySlotWood.get_height()/3,self.DisplaySlotIronFarm)
             elif  Map.recipieFarmId == 2 or Map.recipieFarmId == 3 :    
                 draw_text(f"{Map.Inventory.get('seed', 0)}/{Seeds_required}",tutorial_font,currentColorSeed,numbermatWoodX , self.DisplaySlotWood.get_height()/3,self.DisplaySlotSeedFarm)
         
         for i in range(5):
             currentImage = None
             if i == 0 :
                currentImage = self.Hoe
             if i == 1 :
                 currentImage = self.PotatoSeeds
             if i == 2 :
                 currentImage = self.HaySeeds    
             slot = getattr(self, f"FarmSlot{i+1}")
             x = self.FarmX + 1
             y = self.FarmY + i * (slot.get_height() + 10)
             self.FarmSlotPos = getattr(self, "FarmSlotPos", {})
             self.FarmSlotPos[i] = (x, y)
             if currentImage != None :
                slot.blit(currentImage , (10,10))
             screen.blit(slot, ( x  , y))
         
         screen.blit(self.CraftThingFarmer, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 0.85 ,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 2  ))
         screen.blit(self.DisplaySlotWoodFarm, (self.FarmX + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.15,self.FarmY + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.5))
         screen.blit(self.DisplaySlotIronFarm, (self.FarmX + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.15,self.FarmY + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.1 ))
         screen.blit(self.DisplaySlotSeedFarm, (self.FarmX + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.15,self.FarmY + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.5))

     def CraftFarm(self):
             recipe = Map.CurrentRecipieFarm
             wood_required = recipe.get("Wood", 0)
             Iron_required = recipe.get("IronIngot", 0)
             Seeds_required = recipe.get("seed", 0)
             if Map.Inventory.get('Wood', 0) >= wood_required and Map.Inventory.get('IronIngot', 0) >= Iron_required and Map.Inventory.get('seed', 0) >= Seeds_required and not inventoryFull:
                 if Map.recipieFarmId == 1 and not Map.HasItem("Hoe") :
                     Map.AddItem("Hoe")
                     Map.RemoveItem("Wood",20)
                     Map.RemoveItem("IronIngot",10)
                 if Map.recipieFarmId == 2 :
                     Map.AddItem("PotatoSeeds")
                     Map.RemoveItem("seed",2)    
                 if Map.recipieFarmId == 3:
                     Map.AddItem("HaySeeds")
                     Map.RemoveItem("seed",2)         

     def MappingDisplay(self):
         self.CraftThingMap.fill((0,0,0,0))
         self.DisplaySlotHayMap.fill((0,0,0,0))
         self.DisplaySlotPapperMap.fill((0,0,0,0))
         currentColorHay = (255,255,255)
         currentColorPapper = (255,255,255)
         matXWood = self.DisplaySlotHayMap.get_width()/2 - self.Wood.get_width()
         numbermatWoodX = matXWood + matXWood + matXWood /1.3
         recipe = Map.CurrentRecipieMap
         Hay_required = recipe.get("Hay", 0)
         Papper_required = recipe.get("Papper", 0)
         screen.blit(self.MappingBackground, (self.MappingX, self.MappingY))
         screen.blit(self.CraftButton, self.CraftButtonRect)
         if Map.recipieMapId == 1:
                self.CraftThingMap.blit(self.Papper,(0,0))
         elif Map.recipieMapId == 2:   
                 self.CraftThingMap.blit(self.Map,(0,0))
         if Map.Inventory.get('Hay', 0) >= Hay_required:
             currentColorHay = (0,255,0)
         if Map.Inventory.get('Papper', 0) >= Papper_required:
             currentColorPapper = (0,255,0)
         if  Map.recipieMapId == 1 :
            self.DisplaySlotHayMap.blit(self.Hay,(matXWood,0)) 
         if  Map.recipieMapId == 2 :
             self.DisplaySlotPapperMap.blit(self.Papper,(matXWood,0))
         if  Map.recipieMapId == 1 :
            draw_text(f"{Map.Inventory.get('Hay', 0)}/{Hay_required}",tutorial_font,currentColorHay,numbermatWoodX , self.DisplaySlotWood.get_height()/3 ,self.DisplaySlotHayMap) 
         if  Map.recipieMapId == 2 :
                     draw_text(f"{Map.Inventory.get('Papper', 0)}/{Papper_required}",tutorial_font,currentColorPapper,numbermatWoodX , self.DisplaySlotWood.get_height()/3 ,self.DisplaySlotPapperMap) 
         for i in range(5):
                      currentImage = None
                      if i == 0 :
                         currentImage = self.Papper
                      if i == 1 :
                          currentImage = self.Map  
                      slot = getattr(self, f"MapSlot{i+1}")
                      x = self.FarmX + 1
                      y = self.FarmY + i * (slot.get_height() + 10)
                      self.MapSlotPos = getattr(self, "MapSlotPos", {})
                      self.MapSlotPos[i] = (x, y)
                      if currentImage != None :
                         slot.blit(currentImage , (10,10))
                      screen.blit(slot, ( x  , y))
         offsetX = self.CraftThingMap.get_width() / 10
         offsetY = self.CraftThingMap.get_height() / 10
         screen.blit(self.CraftThingMap, (self.CraftX + self.CraftBase.get_height() - self.CraftButton.get_width() * 0.85 + offsetX,self.CraftY + self.CraftBase.get_height() - self.CraftButton.get_width() * 2 + offsetY))
         screen.blit(self.DisplaySlotPapperMap , (self.FarmX + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.15,self.FarmY + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.5))  
         screen.blit(self.DisplaySlotHayMap , (self.FarmX + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.15,self.FarmY + self.FarmerBg.get_height() - self.CraftButtonFarmer.get_width() * 1.5))  

     def CraftMap(self):
                 recipe = Map.CurrentRecipieMap
                 Hay_required = recipe.get("Hay", 0)
                 Papper_required = recipe.get("Papper", 0)
                 if Map.Inventory.get('Hay', 0) >= Hay_required and Map.Inventory.get('Papper', 0) >= Papper_required:
                     if Map.recipieMapId == 1:
                         Map.AddItem("Papper")
                         Map.RemoveItem("Hay",15)
                     if Map.recipieMapId == 2 and not Map.HasItem("Map"):
                         Map.AddItem("Map")
                         Map.RemoveItem("Papper",10)    

player = Player(ScreenWidth/2,ScreenHeight/2)
Map = Generate(screen)
cows = [Cow(ScreenWidth, ScreenHeight) for i in range(5)]
pigs = [Pigs() for i in range(5)]
Zombie = []
Camera = Cameraa.Camera(player)
inventory = Inventory()
text_font = pygame.font.SysFont("None" , 30)
tutorial_font = pygame.font.SysFont("None" , 30)
big_font = pygame.font.SysFont("None", 40)
bigger_font = pygame.font.SysFont("None", 50)      
MASSIVE_font = pygame.font.SysFont("None", 80)
class World():
    def __init__(self):
        self.TimeOffset = 0
        self.CurrentDayPart = "Day"
        self.CurrentPage = 1
        self.BackgroundSettings = pygame.image.load("TileSet/SettingsBg.png").convert_alpha()
        self.Page1 = pygame.image.load("TileSet/BookPage1.png").convert_alpha()
        self.Page2 = pygame.image.load("TileSet/BookPage2.png").convert_alpha()
        self.Page3 = pygame.image.load("TileSet/BookPage3.png").convert_alpha()
        self.GuideBook = pygame.image.load("TileSet/GuideBook.png").convert_alpha()
        self.x = Map.x + Map.MiniMap.get_width() - self.GuideBook.get_width()
        self.y = Map.y + Map.MiniMap.get_height()
        self.Maplessy = Map.y 
        self.DaytimeState = 0
        self.LastTriggered = 0
        self.DayDirection = 10
        self.rectBook = self.GuideBook.get_rect()
    def UpdateBookPosition(self, has_map):
        if has_map:
            self.rectBook.topright = (Map.x + Map.MiniMap.get_width(),Map.y + Map.MiniMap.get_height())
        else:
            self.rectBook.topright = (ScreenWidth - 20,20)
    def DisplayPage(self):
        x = ScreenWidth / 2 - self.Page1.get_width() /2
        y = ScreenHeight / 2 - self.Page1.get_height()/2
        if self.CurrentPage == 1 :
            screen.blit(self.Page1, (x , y))
        if self.CurrentPage == 2 :
            screen.blit(self.Page2, (x , y))
        if self.CurrentPage == 3 :
            screen.blit(self.Page3, (x , y))
    def SetHour(self, hour):
        self.TimeOffset = (hour - 7) * 60 - pygame.time.get_ticks() // 1000
        self.LastTriggered = 0
    def DaytimeThing(self):
        self.Timer = pygame.time.get_ticks()
        Min = int(self.Timer // 1000 + self.TimeOffset)
        Hour = (Min / 60 + 7) % 24
        if Hour >= 6 and Hour < 7:
            self.CurrentDayPart = "Sun rise"
        elif Hour >= 7 and Hour < 22:
            self.CurrentDayPart = "Day"
        elif Hour >= 22 and Hour < 23:
            self.CurrentDayPart = "Sun set"
        else:
            self.CurrentDayPart = "Night"
        if self.CurrentDayPart == "Sun rise":
            if Min >= self.LastTriggered:
                self.LastTriggered = Min + 3
                self.DaytimeState = max(0, self.DaytimeState - 10)
        if self.CurrentDayPart == "Day":
                    self.DaytimeState = 0        
        if self.CurrentDayPart == "Sun set":
                if Min >= self.LastTriggered:
                    self.LastTriggered = Min + 3
                    self.DaytimeState = min(200, self.DaytimeState + 10)
        if self.CurrentDayPart == "Night":
            self.DaytimeState = 200
        Hours = int(Hour)
        Minutes = int((Hour % 1) * 60)
        self.TimeText = f"{Hours:02d}:{Minutes:02d}"
class Mains():
    def __init__(self):
        self.Green = pygame.image.load("TileSet/GreenPlayer.png").convert_alpha()
        self.GreenRect = self.Green.get_rect(topleft = (ScreenWidth/3.1 - self.Green.get_width(),ScreenHeight/2.5))
        self.Yellow = pygame.image.load("TileSet/YellowPlayer.png").convert_alpha()
        self.YellowRect = self.Yellow.get_rect(topleft = (ScreenWidth/3.1 - self.Green.get_width() * 2.3,ScreenHeight/2.5))
        self.Blue = pygame.image.load("TileSet/BluePlayer.png").convert_alpha()
        self.BlueRect = self.Blue.get_rect(topleft = (ScreenWidth/3.1 - self.Green.get_width(),ScreenHeight/2))
        self.Red = pygame.image.load("TileSet/Red_Player.png").convert_alpha()
        self.RedRect = self.Red.get_rect(topleft = (ScreenWidth/3.1 - self.Green.get_width() * 2.3,ScreenHeight/2))
        self.BackgroundSettings = pygame.image.load("TileSet/SettingsBg.png").convert_alpha()
        self.PlayPause = pygame.image.load("TileSet/PlayPaused.png").convert_alpha()
        self.QuitPause = pygame.image.load("TileSet/QuitPaused.png").convert_alpha()
        self.MenuPause = pygame.image.load("TileSet/MenuPaused.png").convert_alpha()
        self.PlayPauseRects = self.PlayPause.get_rect(topleft = (ScreenWidth / 2.45,ScreenHeight/4))
        self.MenuPauseRects = self.MenuPause.get_rect(topleft = (ScreenWidth / 2.45,ScreenHeight/2.6))
        self.QuitPausedRects = self.MenuPause.get_rect(topleft = (ScreenWidth / 2.45,ScreenHeight/1.9))
        self.Pausebg = pygame.Surface((ScreenWidth, ScreenHeight),pygame.SRCALPHA)
        self.Pausebg.fill((0, 0, 0, 125))
        self.Losebg = pygame.Surface((ScreenWidth, ScreenHeight),pygame.SRCALPHA)
        self.Losebg.fill((125, 0, 0, 125))
        self.quit = pygame.image.load("TileSet/Quit.png").convert_alpha()
        self.Settings = pygame.image.load("TileSet/Settings.png").convert_alpha()
        self.Background = pygame.image.load("TileSet/MenuBackground.png").convert_alpha()
        self.Title = pygame.image.load("TileSet/MenuTitle.png").convert_alpha()
        self.Play = pygame.image.load("TileSet/Play.png").convert_alpha()
        self.titleX = ScreenWidth - self.Title.get_width()*2
        self.titleY = 0 + self.Title.get_height()
        self.PlayX = self.titleX + self.Play.get_width()/ 2.5
        self.PlayY = self.titleY + self.Title.get_height() + self.Play.get_height()
        self.SettingsY = self.PlayY + self.Play.get_height()
        self.QuitY = self.SettingsY + self.Play.get_height()
        self.PlayRect = self.Play.get_rect(topleft=(self.PlayX, self.PlayY))
        self.SettingsRect = self.Play.get_rect(topleft=(self.PlayX, self.SettingsY +self.Play.get_height() /3 ))
        self.QuitsRect = self.Play.get_rect(topleft=(self.PlayX, self.QuitY + self.Play.get_height() /1.5 ))
        self.ToMenuDeath = pygame.image.load("TileSet/MenuPaused.png").convert_alpha()
        self.MenuDeathRects = self.ToMenuDeath.get_rect(topleft = (ScreenWidth / 2.45,ScreenHeight/2.6))
        self.QuitDeath = pygame.image.load("TileSet/QuitPaused.png").convert_alpha()
        self.QuitDeathRects = self.ToMenuDeath.get_rect(topleft = (ScreenWidth / 2.45,ScreenHeight/1.9))

Wilderness = World()
Menus = Mains()
gui_rects = [inventory.rectBackPack,inventory.rectBuilding,inventory.rectInvetory,inventory.rectGui,Wilderness.rectBook]

class Slider():
    def __init__(self , pos:  tuple , size:tuple , initial_value : float , min: int , max: int ):
        self.pos = pos 
        self.size = size 

        self.slider_left = self.pos[0] - (size[0]//2) # gets the left side of the slider 
        self.slider_right = self.pos[0] + (size[0]//2) # ge5ts the right side of the slider
        self.slider_top = self.pos[1] - (size[1]//2) #takes the top of the slider 

        self.min  = min 
        self.max = max 
        self.initial = (self.slider_right - self.slider_left)* initial_value # this is an %

        self.container_rect = pygame.Rect(self.slider_left , self.slider_top , self.size[0] , self.size[1])
        self.button_rect = pygame.Rect(self.slider_left +self.initial - 5 , self.slider_top, 10, self.size[1])
    def render(self , app):
        pygame.draw.rect(app , "darkgray" , self.container_rect)
        pygame.draw.rect(app , "blue" , self.button_rect)
    def MoveSlide(self , mouse):
        self.button_rect.centerx = mouse[0]
    def get_value(self):
        valueRange = self.slider_right - self.slider_left -1
        buttonVal = self.button_rect.centerx - self.slider_left
        return (buttonVal/valueRange)*(self.max-self.min)+self.min
slider = [Slider((ScreenWidth/4.6,ScreenHeight/5) , (400,30),0 , 0 ,255)]

class Health():
    def __init__(self, x, y, w, h, maxHp):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.hp = maxHp
        self.Max = maxHp
        self.Flicker = False
        self.FlickerTimer = 0
        self.FlickerTiem = 100  
        self.Visible = True
        self.Iframed = False
    def Draw(self,display):
        if self.hp > 1 :
            Ratio = self.Max / self.hp
        else :
            Ratio = 1
        pygame.draw.rect(display,"black",(self.x , self.y , self.h ,self.w))
        pygame.draw.rect(display,"Red",(self.x , self.y , self.h/Ratio ,self.w))
    def Iframes(self, player):
     if self.Flicker:
        CurrentTime = pygame.time.get_ticks()
        if CurrentTime - self.FlickerTimer >= self.FlickerTiem:
            self.Visible = not self.Visible
            self.FlickerTimer = CurrentTime
        if CurrentTime - self.FlickerStart >= 2000:
            self.Iframed = False
            self.Flicker = False
            self.Visible = True
     else:
        self.Visible = True
    def TakeDamage(self, Damage):
     if not self.Iframed:
        self.hp -= Damage
        health_bar.Iframes(player)
        self.Iframed = True
        self.Flicker = True
        self.FlickerStart = pygame.time.get_ticks()
        self.FlickerTimer = pygame.time.get_ticks()

class Stanima():
    def __init__(self, x, y, w, h, maxStanima):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.Stanima = maxStanima
        self.Max = maxStanima
    def Draw(self,display):
        Ratio = self.Max / self.Stanima
        pygame.draw.rect(display,"black",(self.x , self.y , self.h ,self.w))
        pygame.draw.rect(display,"Yellow",(self.x , self.y , self.h/Ratio ,self.w))

class Hungry():
    def __init__(self, x, y, w, h, maxhunger):
        self.x = x
        self.y = y
        self.w = w
        self.h = h
        self.Hunger = maxhunger
        self.Max = maxhunger
    def Draw(self,display):
        Ratio = self.Max / self.Hunger
        pygame.draw.rect(display,"black",(self.x , self.y , self.h ,self.w))
        pygame.draw.rect(display,"brown",(self.x , self.y , self.h/Ratio ,self.w))


def draw_text(text , font , text_color , x ,y ,screen):
    img = font.render(text , True , text_color)
    screen.blit(img,(x,y))

def Restart():
    global LockWater , LastTriggered
    LockWater = False
    player.PlayerRespawn()
    Map.Regenerate()
    Map.GenerateStone()
    Map.GrowNow()
    cows.clear()
    cows.extend(Cow(ScreenWidth, ScreenHeight) for i in range(5))
    LastTriggered = 0
Goal = 0
idk = False
def SleepTimer():
    global Anim, Sleep, Goal , idk
    TimerSleep = pygame.time.get_ticks() / 1000
    if idk :
        Goal = TimerSleep + 2
        idk = False
    if TimerSleep >= Goal:
        if Wilderness.CurrentDayPart == "Day":
            Wilderness.SetHour(23)    
        elif Wilderness.CurrentDayPart == "Night":
            Wilderness.SetHour(7)       
        elif Wilderness.CurrentDayPart == "Sun set":
            Wilderness.SetHour(6)      
        elif Wilderness.CurrentDayPart == "Sun rise":
            Wilderness.SetHour(22)   
        Sleep = False
        Anim = 0
LastTriggered = 0
def GenerateCows():
        global LastTriggered
        Timer = pygame.time.get_ticks()
        sec = Timer/ 1000
        if sec >= LastTriggered:
            LastTriggered = sec + 30
            for i in range(rng.randint(1, 7)):
                newCow = Cow(ScreenWidth, ScreenHeight)
                newCow.Respawn(Map)
                cows.append(newCow)
                newCow.pos.x = max(0, min(newCow.pos.x, Map.Map_Width - newCow.width))
                newCow.pos.y = max(0, min(newCow.pos.y, Map.Map_Height - newCow.height))
                cows.append(newCow)
def GeneratePigs():
        global LastTriggered
        Timer = pygame.time.get_ticks()
        sec = Timer/ 1000
        if sec >= LastTriggered:
            LastTriggered = sec + 30
            for i in range(rng.randint(1, 7)):
                newPig = Pigs()
                newPig.Respawn(Map)
                pigs.append(newPig)
                newPig.pos.x = max(0, min(newPig.pos.x, Map.Map_Width - newPig.width))
                newPig.pos.y = max(0, min(newPig.pos.y, Map.Map_Height - newPig.height))
def GenerateZombies():
        global LastTriggered
        Timer = pygame.time.get_ticks()
        sec = Timer/ 1000
        if sec >= LastTriggered:
            LastTriggered = sec + 70
            for i in range(rng.randint(1, 7)):
                newzombie = Pigs()
                newzombie.Respawn(Map)
                Zombie.append(newzombie)
                newzombie.pos.x = max(0, min(newzombie.pos.x, Map.Map_Width - newzombie.width))
                newzombie.pos.y = max(0, min(newzombie.pos.y, Map.Map_Height - newzombie.height))
def HandleZombies():
    if Wilderness.CurrentDayPart != "Night":
        Zombie.clear()
    elif len(Zombie) == 0:
        for i in range(rng.randint(1, 7)):
            newzombie = Zombies()
            newzombie.Respawn(Map)
            newzombie.pos.x = max(0, min(newzombie.pos.x, Map.Map_Width - newzombie.width))
            newzombie.pos.y = max(0, min(newzombie.pos.y, Map.Map_Height - newzombie.height))
            Zombie.append(newzombie)


health_bar = Health( ScreenWidth / 50 , ScreenHeight - ScreenHeight / 15 , ScreenHeight / 30, ScreenWidth / 5, 100)     
stanima_bar = Stanima( ScreenWidth / 50 , ScreenHeight - ScreenHeight / 11 , ScreenHeight / 65, ScreenWidth / 5, 100)
hunger_bar = Hungry(ScreenWidth / 50, ScreenHeight - ScreenHeight / 8, ScreenHeight / 65, ScreenWidth / 5, 100) 
async def main():
    global Game , player , Map , Camera , Building, ScreenWidth ,ScreenHeight , DraggingForward , Started , Inventoring , WoodMode , StoneMode , Utility , ViewingChest, LockWater , Booking ,Playing ,Settings,Paused,Crafting,HasTourch,Bright,Red,Green ,Blue , Yellow , Cooking ,inventoryFull,FilledBucket,Sleep,Anim,idk ,health_bar,Lost,FarmCrafting,Mapping,HasMap,Menuing
    while Game:
        if Playing :
            HasMap = Map.HasItem("Map")
            Wilderness.UpdateBookPosition(HasMap)
            if Red:
                Map.PlayerCode = 1003
            elif Green:
                Map.PlayerCode = 1001
            elif Blue:
                Map.PlayerCode = 1002
            else:
                Map.PlayerCode = 1000
            Map.ReadLayer(player, cows, pigs)# Not problem
            if not Paused and not Lost:
                screen.fill("black")
            Map.Load(screen, Camera)# Not problem
            if not Paused and not Lost and not Menuing:
                player.UpdatePlayer()
            if not LockWater : # Not Problem
                Map.GenerateWater(screen, Camera, False, 0)
                Map.GenerateWater(screen, Camera, False, 1)
                Map.GenerateWater(screen, Camera, True, 2)
                Map.GenerateWater(screen, Camera, True, 3)
                Map.GenerateWater(screen, Camera, True, 4)
                LockWater = True
            if Started:
                Map.GrowNow()
                Started = False
            Map.LoadLayer2(Camera , screen)
            if not Paused and not Lost:
                if len(cows) < 15:
                    GenerateCows()
                for cow in cows:
                    cow.CowUpdate(Map, player.pos)
            for cow in cows:
                cow.DrawCow(screen, Camera)
            if not Paused and not Lost:
                if len(pigs) < 15:
                    GeneratePigs()
                for pig in pigs:
                    pig.UpdatePigs(Map,player.pos)
            for pig in pigs:
                    pig.DrawPig(screen, Camera)  
            if not Paused and not Lost:
                HandleZombies()
                for z in Zombie:
                 z.UpdateZombie(Map, player.pos,player,health_bar)    
                for z in Zombie:
                 z.ZombieDisplay(screen, Camera)  
            if health_bar.Visible :
                screen.blit(player.image, (player.pos.x - Camera.offset.x , player.pos.y - Camera.offset.y))
            Map.LoadLayer3(Camera, screen)
            Camera.camera_draw(Map)
            if Building:
                    Map.draw_CurrentSelected(screen , (255,255,255) , Camera)
                    draw_text(f"Building", MASSIVE_font, (255,255,255), ScreenWidth / 2.3, 20, screen)
            inventory.DragForward(inventory.rectBackPack , inventory.Limit , 0 , inventory.LimitBuild)
            if not Paused and not Lost:
                Wilderness.DaytimeThing()
                Map.DrawLight(screen, 150, Camera, Wilderness.DaytimeState,player,HasTourch)
            screen.blit(inventory.Inventory , inventory.rectInvetory)
            screen.blit(inventory.BuildGui, inventory.rectGui)
            inventory.UpdateInventory()
            inventory.DebugInventoryPositions()
            inventory.DebugBuildPositions()
            screen.blit(inventory.BackPack , inventory.rectBackPack)
            screen.blit(inventory.Builder , inventory.rectBuilding)
            Map.Recipie()
            Map.FarmRecipie()
            Map.MapRecipie()
            if not Paused and not Lost:
                Map.Grow()
            if not Menuing:
                Map.CheckClose(player.pos)
            if HasMap:
                Map.UpdateMinimap(screen , player,cows,pigs)
            screen.blit(Wilderness.GuideBook , Wilderness.rectBook)
            if Booking :
                Wilderness.DisplayPage()
            Map.ChestDisplay(screen ,  ScreenWidth )
            if Building:
                inventory.DisplayDetails()
            if Crafting:
                inventory.DisplayCraft()
            if FarmCrafting :
                inventory.DisplayFarmerCraft()
            if Map.HasItem("Tourch"):
                HasTourch = True
            else :
                HasTourch = False
            if Cooking :
                inventory.DisplayFurncae()
            if Mapping:
                inventory.MappingDisplay()
            if Map.HasItem("Clock"):
                draw_text(f"{Wilderness.TimeText}", tutorial_font, (255, 255, 255),Wilderness.x + Wilderness.GuideBook.get_width()/2 , Wilderness.y + Wilderness.GuideBook.get_height()* 1.2 , screen)
            Map.Cook()
            if not Paused and not Lost:
                health_bar.Iframes(player)
            health_bar.Draw(screen)
            stanima_bar.Draw(screen)
            hunger_bar.Draw(screen)
            if Paused:
                screen.blit(Menus.Pausebg,(0,0))
                draw_text("Paused", MASSIVE_font, (255,255,255), ScreenWidth / 2.3, 20, screen)
                screen.blit(Menus.PlayPause, Menus.PlayPauseRects)
                screen.blit(Menus.MenuPause,Menus.MenuPauseRects)
                screen.blit(Menus.QuitPause , Menus.QuitPausedRects)
                mouse_pos = pygame.mouse.get_pos()
                if Menus.PlayPauseRects.collidepoint(mouse_pos) or Menus.MenuPauseRects.collidepoint(mouse_pos) or Menus.QuitPausedRects.collidepoint(mouse_pos) :
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                else:
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            if Lost:
                screen.blit(Menus.Losebg,(0,0))
                draw_text("Defeated", MASSIVE_font, (255,255,255), ScreenWidth / 2.3, 20, screen)
                screen.blit(Menus.ToMenuDeath, Menus.MenuDeathRects)
                screen.blit(Menus.QuitDeath , Menus.QuitDeathRects)
                mouse_pos = pygame.mouse.get_pos()
                if Menus.MenuDeathRects.collidepoint(mouse_pos) or Menus.QuitDeathRects.collidepoint(mouse_pos) :
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
                else:
                    pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            if Sleep:
                Anim = min(Anim + 10, 255)
                Sleeper.fill((0, 0, 0, Anim))
                screen.blit(Sleeper, (0, 0))
                SleepTimer()

            Map.GuiRects = gui_rects
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and inventory.CraftButtonRect.collidepoint(event.pos) and Crafting:
                        inventory.Craft()
                    if event.button == 1 and inventory.CraftButtonRect.collidepoint(event.pos) and Mapping:
                        inventory.CraftMap()
                    if event.button == 1 and inventory.CraftButtonFarmRect.collidepoint(event.pos) and FarmCrafting:
                            inventory.CraftFarm()
                    if Crafting:
                        for i in range(5):
                            pos = inventory.CraftSlotPos[i]
                            size = getattr(inventory, f"CraftSlot{i+1}").get_size()
                            if pygame.Rect(pos, size).collidepoint(event.pos) :
                                if i == 0 :
                                    Map.recipieId = 1
                                elif i == 1 :
                                    Map.recipieId = 2
                                elif i == 2 :
                                    Map.recipieId = 3
                                elif i == 3 :
                                    Map.recipieId = 4
                                elif i == 4:
                                    Map.recipieId = 5
                    if FarmCrafting:
                        for i in range(5):
                            pos = inventory.FarmSlotPos[i]
                            size = getattr(inventory, f"FarmSlot{i+1}").get_size()
                            if pygame.Rect(pos, size).collidepoint(event.pos) :
                                if i == 0 :
                                    Map.recipieFarmId = 1
                                if i == 1 :
                                     Map.recipieFarmId = 2
                                if i == 2 :
                                     Map.recipieFarmId = 3
                    if Mapping:
                        for i in range(5):
                            pos = inventory.MapSlotPos[i]
                            size = getattr(inventory, f"FarmSlot{i+1}").get_size()
                            if pygame.Rect(pos, size).collidepoint(event.pos) :
                                if i == 0 :
                                    Map.recipieMapId = 1
                                if i == 1 :
                                    Map.recipieMapId = 2
                if event.type == pygame.MOUSEBUTTONDOWN:
                    #============
                    if event.button == 1:
                        if Cooking:
                            if inventory.FurnaceProductRect.collidepoint(event.pos):
                                for name, amount in list(Map.FurnaceProduct.items()):
                                    if amount > 0:
                                        Map.ExchangeToInventoryProduct(name, amount)
                            if inventory.FurnaceFuelRect.collidepoint(event.pos):
                                Map.ExchangeToInventoryFuel("Wood", Map.FurnaceFuel.get("Wood", 0))
                            if inventory.FurnaceMaterialRect.collidepoint(event.pos):
                                for name, amount in list(Map.FurnaceMaterial.items()):
                                    if amount > 0:
                                        Map.ExchangeToInventoryMat(name, amount)                     
                            for i in range(7):
                                pos = getattr(inventory, f"InventorySlotPos{i+1}")
                                size = getattr(inventory, f"InventorySlot{i+1}").get_size()
                                if pygame.Rect(pos, size).collidepoint(event.pos):
                                    material = inventory.SlotMaterial.get(i)      
                                    if material == "Iron":
                                        Map.ExchangeToFurnaceMat("Iron", Map.Inventory.get("Iron", 0))
                                    if material == "Meat":
                                        Map.ExchangeToFurnaceMat("Meat", Map.Inventory.get("Meat", 0))
                                    if material == "Potato":
                                        Map.ExchangeToFurnaceMat("Potato", Map.Inventory.get("Potato", 0))
                                    if material == "Pork":
                                        Map.ExchangeToFurnaceMat("Pork", Map.Inventory.get("Pork", 0))
                                    if material == "Hay":
                                        Map.ExchangeToFurnaceMat("Hay", Map.Inventory.get("Hay", 0))
                                    if material == "Wood":
                                        Map.ExchangeToFurnaceFuel("Wood", Map.Inventory.get("Wood", 0))     
                        if Map.ViewingChest:
                            for i in range(7):
                                pos = getattr(inventory, f"InventorySlotPos{i+1}")
                                size = getattr(inventory, f"InventorySlot{i+1}").get_size()
                                if pygame.Rect(pos, size).collidepoint(event.pos):
                                    material = inventory.SlotMaterial.get(i)      
                                    if material == "seed":
                                        Map.ExchangeToChest("seed", Map.Inventory.get("seed", 0))
                                    if material == "Wood":
                                        Map.ExchangeToChest("Wood", Map.Inventory.get("Wood", 0))
                                    if material == "Stone":
                                        Map.ExchangeToChest("Stone", Map.Inventory.get("Stone", 0))
                                    if material == "Pickaxe":
                                        Map.ExchangeToChest("Pickaxe", Map.Inventory.get("Pickaxe", 0))
                                    if material == "Axe":
                                        Map.ExchangeToChest("Axe", Map.Inventory.get("Axe", 0))
                                    if material == "Tourch":
                                        Map.ExchangeToChest("Tourch", Map.Inventory.get("Tourch", 0))
                                    if material == "Iron":
                                        Map.ExchangeToChest("Iron", Map.Inventory.get("Iron", 0))
                                    if material == "Clock":
                                        Map.ExchangeToChest("Clock", Map.Inventory.get("Clock", 0))
                                    if material == "IronIngot":
                                        Map.ExchangeToChest("IronIngot", Map.Inventory.get("IronIngot", 0))
                                    if material == "Hoe":
                                        Map.ExchangeToChest("Hoe", Map.Inventory.get("Hoe", 0))
                                    if material == "PotatoSeeds":
                                        Map.ExchangeToChest("PotatoSeeds",  Map.Inventory.get("PotatoSeeds", 0))
                                    if material == "Meat":
                                        Map.ExchangeToChest("Meat", Map.Inventory.get("Meat", 0))
                                    if material == "CookedMeat":
                                        Map.ExchangeToChest("CookedMeat", Map.Inventory.get("CookedMeat", 0))
                                    if material == "Potato":
                                        Map.ExchangeToChest("Potato", Map.Inventory.get("Potato", 0))
                                    if material == "Potato":
                                        Map.ExchangeToChest("Potato", Map.Inventory.get("Potato", 0))
                                    if material == "Bucket":
                                        Map.ExchangeToChest("Bucket", Map.Inventory.get("Bucket", 0))
                                    if material == "Pork":
                                        Map.ExchangeToChest("Pork", Map.Inventory.get("Pork", 0))
                                    if material == "CookedPork":
                                        Map.ExchangeToChest("CookedPork", Map.Inventory.get("CookedPork", 0))
                                    if material == "HaySeeds":
                                        Map.ExchangeToChest("HaySeeds", Map.Inventory.get("HaySeeds", 0))
                                    if material == "Hay":
                                        Map.ExchangeToChest("Hay", Map.Inventory.get("Hay", 0))
                                    if material == "Bread":
                                        Map.ExchangeToChest("Bread", Map.Inventory.get("Bread", 0))
                                    if material == "Papper":
                                        Map.ExchangeToChest("Papper", Map.Inventory.get("Papper", 0))
                                    if material == "Map":
                                        Map.ExchangeToChest("Map", Map.Inventory.get("Map", 0))
                                    if material == "ZombieFlesh":
                                        Map.ExchangeToChest("ZombieFlesh", Map.Inventory.get("ZombieFlesh", 0))
                                                                                                                        
                                                                                    
                        if Map.ViewingChest:
                            for i in range(25):
                                pos = Map.ChestSlotPos[i]
                                size = Map.ChestSlots[i].get_size()
                                if pygame.Rect(pos, size).collidepoint(event.pos):
                                    material = Map.MaterialChestList.get(i)      
                                    if material == "seed":
                                        Map.ExchangeToInventory("seed", Map.ChestInventoryItems.get("seed", 0))
                                    if material == "Wood":
                                        Map.ExchangeToInventory("Wood", Map.ChestInventoryItems.get("Wood", 0))
                                    if material == "Stone":
                                        Map.ExchangeToInventory("Stone", Map.ChestInventoryItems.get("Stone", 0))
                                    if material == "Pickaxe":
                                        Map.ExchangeToInventory("Pickaxe", Map.ChestInventoryItems.get("Pickaxe", 0))
                                    if material == "Axe":
                                        Map.ExchangeToInventory("Axe", Map.ChestInventoryItems.get("Axe", 0))
                                    if material == "Tourch":
                                        Map.ExchangeToInventory("Tourch", Map.ChestInventoryItems.get("Tourch", 0))
                                    if material == "Iron":
                                        Map.ExchangeToInventory("Iron", Map.ChestInventoryItems.get("Iron", 0))
                                    if material == "Clock":
                                        Map.ExchangeToInventory("Clock", Map.ChestInventoryItems.get("Clock", 0))
                                    if material == "IronIngot":
                                        Map.ExchangeToInventory("IronIngot", Map.ChestInventoryItems.get("IronIngot", 0))
                                    if material == "Hoe":
                                        Map.ExchangeToInventory("Hoe", Map.ChestInventoryItems.get("Hoe", 0))
                                    if material == "PotatoSeeds":
                                        Map.ExchangeToInventory("PotatoSeeds", Map.ChestInventoryItems.get("PotatoSeeds", 0))
                                    if material == "Meat":
                                        Map.ExchangeToInventory("Meat", Map.ChestInventoryItems.get("Meat", 0))
                                    if material == "CookedMeat":
                                        Map.ExchangeToInventory("CookedMeat", Map.ChestInventoryItems.get("CookedMeat", 0))
                                    if material == "Potato":
                                        Map.ExchangeToInventory("Potato", Map.ChestInventoryItems.get("Potato", 0))
                                    if material == "Bucket":
                                        Map.ExchangeToInventory("Bucket", Map.ChestInventoryItems.get("Bucket", 0))
                                    if material == "Pork":
                                        Map.ExchangeToInventory("Pork" , Map.ChestInventoryItems.get("Pork", 0))
                                    if material == "CookedPork":
                                        Map.ExchangeToInventory("CookedPork" , Map.ChestInventoryItems.get("CookedPork", 0))
                                    if material == "HaySeeds":
                                        Map.ExchangeToInventory("HaySeeds" , Map.ChestInventoryItems.get("HaySeeds", 0))
                                    if material == "Hay":
                                        Map.ExchangeToInventory("Hay" , Map.ChestInventoryItems.get("Hay", 0))
                                    if material == "Bread":
                                        Map.ExchangeToInventory("Bread" , Map.ChestInventoryItems.get("Bread", 0))
                                    if material == "Papper":
                                        Map.ExchangeToInventory("Papper" , Map.ChestInventoryItems.get("Papper", 0))
                                    if material == "Map":
                                        Map.ExchangeToInventory("Map" , Map.ChestInventoryItems.get("Map", 0))
                                    if material == "ZombieFlesh":
                                        Map.ExchangeToInventory("ZombieFlesh" , Map.ChestInventoryItems.get("ZombieFlesh", 0))
                                                    
                        if event.button == 1 and Building:
                            Map.PlaceBuild(Camera)
                        if event.button == 1 and Menus.MenuDeathRects.collidepoint(event.pos) and Lost:
                            Lost = False 
                            Playing = False
                        if event.button == 1 and Menus.QuitDeathRects.collidepoint(event.pos) and Lost:
                            Game = False
                        if event.button == 1 and Menus.PlayPauseRects.collidepoint(event.pos) and Paused:
                            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                            Paused = False
                        if event.button == 1 and Menus.QuitPausedRects.collidepoint(event.pos) and Paused:
                            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                            Game = False
                        if event.button == 1 and Menus.MenuPauseRects.collidepoint(event.pos) and Paused:
                            pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                            Playing = False
                            Paused = False
                        if event.button == 1 and inventory.rectBackPack.collidepoint(event.pos) and not Paused:
                            DraggingForward = not DraggingForward 
                            Inventoring = True
                            Building = False
                        elif event.button == 1 and inventory.rectBuilding.collidepoint(event.pos) and not Paused:
                            DraggingForward = False
                            Inventoring = False
                            Building = not Building
                        elif event.button == 1 and Wilderness.rectBook.collidepoint(event.pos) and not Paused:
                            Inventoring = False
                            Building = False
                            Booking = True
                        if event.button == 1:
                            if pygame.Rect(inventory.BuildSlotPos1,inventory.BuildSlot1.get_size()).collidepoint(event.pos) and not Paused:
                                Map.CurrentBuild = 14
                                WoodMode = True
                                StoneMode = False 
                                Utility = False
                            elif pygame.Rect(inventory.BuildSlotPos2,inventory.BuildSlot2.get_size()).collidepoint(event.pos) and not Paused:
                                Map.CurrentBuild = 31
                                StoneMode = True
                                WoodMode = False
                                Utility = False
                            elif pygame.Rect(inventory.BuildSlotPos3,inventory.BuildSlot3.get_size()).collidepoint(event.pos) and not Paused:
                                Map.CurrentBuild = 40
                                StoneMode = False
                                WoodMode = False
                                Utility = True
                            elif pygame.Rect(inventory.BuildSlotPos7,inventory.BuildSlot7.get_size()).collidepoint(event.pos) and not Paused:
                                Map.CurrentBuild = -2
                                StoneMode = False
                                WoodMode = False
                                Utility = False
                    elif event.button == 3:
                        for i in range(7):
                            pos = getattr(inventory, f"InventorySlotPos{i+1}")
                            size = getattr(inventory, f"InventorySlot{i+1}").get_size()
                            if pygame.Rect(pos, size).collidepoint(event.pos):
                                material = inventory.SlotMaterial.get(i)      
                                if material == "CookedMeat":
                                    Map.RemoveItem("CookedMeat" , 1)
                                    hunger_bar.Hunger += 20
                                    if hunger_bar.Hunger > 100:
                                        hunger_bar.Hunger = 100
                                if material == "Meat":
                                    Map.RemoveItem("Meat" , 1)
                                    hunger_bar.Hunger -= 5
                                    health_bar.hp -= 10
                                    if hunger_bar.Hunger < 0:
                                        hunger_bar.Hunger = 0
                                if material == "BackedPotato":
                                    Map.RemoveItem("BackedPotato" , 1)
                                    hunger_bar.Hunger += 10
                                    if hunger_bar.Hunger > 100:
                                        hunger_bar.Hunger = 100
                                if material == "Potato":
                                    Map.RemoveItem("Potato" , 1)
                                    hunger_bar.Hunger -= 5
                                    health_bar.hp -= 10
                                    if hunger_bar.Hunger < 0:
                                        hunger_bar.Hunger = 0
                                if material == "CookedPork":
                                        Map.RemoveItem("CookedPork" , 1)
                                        hunger_bar.Hunger += 30
                                        if hunger_bar.Hunger > 100:
                                            hunger_bar.Hunger = 100
                                if material == "Bread":
                                        Map.RemoveItem("Bread" , 1)
                                        hunger_bar.Hunger += 50
                                        if hunger_bar.Hunger > 100:
                                            hunger_bar.Hunger = 100
                                if material == "Pork":
                                    Map.RemoveItem("Pork" , 1)
                                    hunger_bar.Hunger -= 5
                                    health_bar.hp -= 10
                                    if hunger_bar.Hunger < 0:
                                        hunger_bar.Hunger = 0
                                if material == "ZombieFlesh":
                                    Map.RemoveItem("ZombieFlesh" , 1)
                                    hunger_bar.Hunger -= 20
                                    health_bar.hp -= 25
                                    if hunger_bar.Hunger < 0:
                                        hunger_bar.Hunger = 0
                #======================================    
                if event.type == pygame.QUIT:
                    Game = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE and not Lost:
                        Paused = True
                    if event.key == pygame.K_e and Booking:
                        Booking = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_q and not Paused:
                      if Map.CheckTile(player) == "Water":
                        FilledBucket = True
                      elif FilledBucket == True:
                          Map.SpillWater(player)
                          FilledBucket = False
                    if event.key == pygame.K_e and Map.NearBed and not Paused:
                        Sleep = True
                        idk = True
                    if event.key == pygame.K_e and Map.CloseTOCrafting and not Paused:
                        Crafting = not Crafting
                        Menuing = not Menuing
                    if event.key == pygame.K_e and Map.CloseTOMapBench and not Paused:
                        Mapping  = not Mapping
                        Menuing = not Menuing
                    if event.key == pygame.K_e and Map.CloseTOFarmerBench and not Paused:
                        FarmCrafting = not FarmCrafting
                        Menuing = not Menuing
                    if event.key == pygame.K_e and Map.CloseTOFurnace and not Paused:
                        Cooking = not Cooking
                        Menuing = not Menuing
                    if event.key == pygame.K_RIGHT:
                        if Wilderness.CurrentPage != 3:
                            Wilderness.CurrentPage += 1 
                    if event.key == pygame.K_LEFT:
                        if Wilderness.CurrentPage != 1:
                            Wilderness.CurrentPage -= 1 
                    if event.key == pygame.K_0 and not Building and not Paused:
                        Map.GrowAll()
                        Map.AddItem("Papper", 100)
                        Map.AddItem("Pickaxe")
                        Map.AddItem("Axe")
                        Map.AddItem("IronIngot" , 50)
                        Map.AddItem("Wood" , 50)
                        Map.AddItem("Stone" , 50)
                if event.type == pygame.KEYDOWN:
                    if WoodMode:
                        if event.key == pygame.K_1 and Building:
                            Map.CurrentBuild = 14
                        if event.key == pygame.K_2 and Building:
                            Map.CurrentBuild = 15
                        if event.key == pygame.K_3 and Building:
                            Map.CurrentBuild = 19
                        if event.key == pygame.K_4 and Building:
                            Map.CurrentBuild = 30
                    if StoneMode:
                        if event.key == pygame.K_1 and Building:
                            Map.CurrentBuild = 31
                        if event.key == pygame.K_2 and Building:
                            Map.CurrentBuild = 32
                        if event.key == pygame.K_3 and Building:
                            Map.CurrentBuild = 33
                        if event.key == pygame.K_4 and Building:
                            Map.CurrentBuild = 34
                    if Utility:
                        if event.key == pygame.K_1 and Building:
                            Map.CurrentBuild = 40
                        if event.key == pygame.K_2 and Building:
                            Map.CurrentBuild = 42
                        if event.key == pygame.K_3 and Building:
                            Map.CurrentBuild = 43
                        if event.key == pygame.K_4 and Building:
                            Map.CurrentBuild = 44
                        if event.key == pygame.K_5 and Building:
                            Map.CurrentBuild = 50
                        if event.key == pygame.K_6 and Building:
                            Map.CurrentBuild = 60
                        if event.key == pygame.K_7 and Building:
                            Map.CurrentBuild = 80
                    if event.key == pygame.K_0 and Building:
                        Map.CurrentBuild = -2
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_e:
                        if Map.NearChest:
                            Map.ViewingChest = not Map.ViewingChest
                        else:
                            Map.ViewingChest = False
                    if event.key == pygame.K_h and not Paused :
                        if Map.HasItem("Hoe"):
                            Map.UseHoe(player)
                    if event.key == pygame.K_e and not Paused and not inventoryFull:
                        cow.HitCow(cows,Map)
                        pig.HitPigs(pigs, Map)
                        if Zombie:
                            Zombie[0].HitZombies(Zombie, Map)
                        if Map.HasItem("Axe"):
                            Map.CutDown()
                        if Map.HasItem("Pickaxe"):
                            Map.MineStone()
                        Map.MineIron()
                        Map.PickUp()
                        Map.GatherPotato(player)
                        if Map.HasItem("PotatoSeeds"):
                            Map.PlantPotato(player)
                    if event.key == pygame.K_t and not Building and not Paused:
                            Map.PlantHay(player)
                    if event.key == pygame.K_r and not Building and not Paused:
                        Map.Plant(player)
                    if event.key == pygame.K_r and Building and Map.CurrentBuild == 15 or event.key == pygame.K_r and Building and Map.CurrentBuild == 19 or event.key == pygame.K_r and Building and Map.CurrentBuild == 32 or event.key == pygame.K_r and Building and Map.CurrentBuild == 33 :
                        Map.WallRotation = (Map.WallRotation + 90) % 360
                        print(Map.WallRotation)
                    if event.key == pygame.K_b:
                        Building = not Building
                    if event.key == pygame.K_v and not Paused:
                        DraggingForward = not DraggingForward
                        Inventoring = DraggingForward
                        Building = False
        elif Settings:
            screen.fill('blue')
            SettingsBackground = pygame.transform.scale(Menus.BackgroundSettings,screen.get_size())
            screen.blit(SettingsBackground,(0,0))
            screen.blit(Menus.Green ,Menus.GreenRect)
            screen.blit(Menus.Yellow ,Menus.YellowRect)
            screen.blit(Menus.Blue ,Menus.BlueRect)
            screen.blit(Menus.Red ,Menus.RedRect)
            mouse = pygame.mouse.get_pos()
            if Menus.GreenRect.collidepoint(mouse) or Menus.YellowRect.collidepoint(mouse) or Menus.BlueRect.collidepoint(mouse) or Menus.RedRect.collidepoint(mouse):
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            for s in slider:
                if s.container_rect.collidepoint(mouse) and pygame.mouse.get_pressed()[0]:
                    s.MoveSlide(mouse)
                s.render(screen)
                Bright = s.get_value()
            draw_text(f"Darkness", bigger_font, (0,0,0), ScreenWidth/2.7,ScreenHeight/5.6, screen)
            draw_text(f"Player Color", bigger_font, (0,0,0), ScreenWidth/2.9,ScreenHeight/2.5, screen)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and Menus.RedRect.collidepoint(event.pos):
                        player.CurrentColor = (255,0,0)
                        Red, Green, Blue, Yellow = True, False, False, False
                    if event.button == 1 and Menus.YellowRect.collidepoint(event.pos):
                        player.CurrentColor = (255,255,0)
                        Red, Green, Blue, Yellow = False, False, False, True
                    if event.button == 1 and Menus.BlueRect.collidepoint(event.pos):
                        player.CurrentColor = (0,0,255)
                        Red, Green, Blue, Yellow = False, False, True, False
                    if event.button == 1 and Menus.GreenRect.collidepoint(event.pos):
                        player.CurrentColor = (0,255,0)
                        Red, Green, Blue, Yellow = False, True, False, False

                if event.type == pygame.QUIT:
                    Game = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_e :
                        Settings = False 
        else: 
            Background = pygame.transform.scale(Menus.Background,screen.get_size())
            Title = pygame.transform.smoothscale(Menus.Title,(int(Menus.Title.get_width() * 1.5),int(Menus.Title.get_height() * 1.5)))
            screen.blit(Background,(0,0))
            screen.blit(Title, (Menus.titleX, Menus.titleY))
            screen.blit(Menus.Play , (Menus.PlayX , Menus.PlayY))
            screen.blit(Menus.Settings ,Menus.SettingsRect)
            screen.blit(Menus.quit ,Menus.QuitsRect)
            mouse_pos = pygame.mouse.get_pos()
            if Menus.SettingsRect.collidepoint(mouse_pos) or Menus.QuitsRect.collidepoint(mouse_pos) or Menus.PlayRect.collidepoint(mouse_pos) :
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_HAND)
            else:
                pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
            for event in pygame.event.get():
                if event.type == pygame.MOUSEBUTTONDOWN:
                    if event.button == 1 and Menus.PlayRect.collidepoint(event.pos):
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        Playing = True
                        Restart()
                        hunger_bar.Hunger = hunger_bar.Max
                        stanima_bar.Stanima = stanima_bar.Max 
                        health_bar.hp = health_bar.Max
                    if event.button == 1 and Menus.SettingsRect.collidepoint(event.pos):
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        Settings = True
                    if event.button == 1 and Menus.QuitsRect.collidepoint(event.pos):
                        pygame.mouse.set_cursor(pygame.SYSTEM_CURSOR_ARROW)
                        Game = False
                if event.type == pygame.QUIT:
                    Game = False
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_ESCAPE :
                            Game = False
        Brightness.fill((0, 0, 0, int(Bright)))
        screen.blit(Brightness, (0, 0))
        pygame.display.update()
        await asyncio.sleep(0)
asyncio.run(main())