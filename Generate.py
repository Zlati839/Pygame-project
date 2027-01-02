import pygame
import math
import random as rng
TileSize = (64 , 64)
MiniTileSize = (4 , 4)
class Generate():
     def __init__(self,screen):
        self.MapBench = pygame.image.load("TileSet/MapTable.png").convert_alpha()
        self.MapBenchMarked = pygame.image.load("TileSet/MapTableMarked.png").convert_alpha()
        self.CropHayDry = pygame.image.load("TileSet/CropHayDry.png").convert_alpha()
        self.CropHayWet = pygame.image.load("TileSet/CropHayWet.png").convert_alpha()
        self.HayGrown = pygame.image.load("TileSet/CropHayGrown.png").convert_alpha()
        self.CropPotatoDry = pygame.image.load("TileSet/CropPotatoDry.png").convert_alpha()
        self.CropPotatoWet = pygame.image.load("TileSet/CropPotatoWet.png").convert_alpha()
        self.PotatoGrown = pygame.image.load("TileSet/CropPotatoGrown.png").convert_alpha()
        self.BedUp = pygame.image.load("TileSet/BedUp.png").convert_alpha()
        self.BedDown = pygame.image.load("TileSet/BedDown.png").convert_alpha()
        self.GuiRects = []
        self.PlayerCode = 1000
        self.recipieId = 2
        self.recipieFarmId = 1
        self.CurrentRecipie = None
        self.CurrentRecipieFarm = None
        self.CurrentRecipieMap = None
        self.ChestFont = pygame.font.SysFont("None" , 30)
        self.ViewingChest = False
        self.RemoveBuilds = False   
        self.LastTriggered = 60
        self.recipieMapId = 1
        self.Width = 64
        self.Height = 64
        self.HighLightI = 0
        self.HighLightQ = 0
        self.waterSizeX = rng.randint(13, 25)
        self.waterSizeY = rng.randint(13, 25)
        self.waterSizeSmollX = rng.randint(5, 10)
        self.waterSizeSmoolY = rng.randint(5, 10)
        self.Map_Width = TileSize[0] * self.Width
        self.Map_Height = TileSize[1] * self.Height
        self.RandomColumn = rng.randint(0, self.Width)
        self.RandomRow = rng.randint(0, self.Height)
        self.ValueAsATileBeing = 0
        self.WallRotation = 0
        self.TileList = []
        self.TileListLayer2 = []
        self.TileListLayer3 = []
        positionx = None
        positiony = None
        # Tiles Images
        self.PotatoGrown = pygame.image.load("TileSet/CropPotatoGrown.png").convert_alpha()
        self.Hoe = pygame.image.load("TileSet/Hoe.png").convert_alpha()
        self.Grass1 =  pygame.image.load("TileSet/Sprite-0001.png").convert_alpha()
        self.Grass2 =  pygame.image.load("TileSet/Sprite-0004.png").convert_alpha()
        self.Water =  pygame.image.load("TileSet/Sprite-0005.png").convert_alpha()
        self.FlowersW =  pygame.image.load("TileSet/Sprite-0002.png").convert_alpha()
        self.FlowersB = pygame.image.load("TileSet/Sprite-0003.png").convert_alpha()
        self.Seed  = pygame.image.load("TileSet/Sprite-0006.png").convert_alpha()
        self.TreeUP = pygame.image.load("TileSet/TreeUP.png").convert_alpha()
        self.TreeDown = pygame.image.load("TileSet/TreeDown.png").convert_alpha()
        self.TreeUPlight = pygame.image.load("TileSet/TreeUPLIGHT.png").convert_alpha()
        self.TreeDownlight = pygame.image.load("TileSet/TreeDownLIGHT.png").convert_alpha()
        self.FloorWood = pygame.image.load("TileSet/WoodFloor.png").convert_alpha()
        self.WallUp = pygame.image.load("TileSet/WallUP.png").convert_alpha()
        self.Door = pygame.image.load("TileSet/Door.png").convert_alpha()
        self.Roof = pygame.image.load("TileSet/WoodRoof.png").convert_alpha()
        self.WallHorizont = pygame.image.load("TileSet/WallHorizontal.png").convert_alpha()
        self.StoneTile = pygame.image.load("TileSet/StoneTiles.png").convert_alpha()
        self.Stone = pygame.image.load("TileSet/Boulder.png").convert_alpha()
        self.Stonelight = pygame.image.load("TileSet/MarkedBoulder.png").convert_alpha()
        self.StoneFloor = pygame.image.load("TileSet/StoonFloor.png").convert_alpha()
        self.StoneWall = pygame.image.load("TileSet/WallUPRock.png").convert_alpha()
        self.StoneDoor = pygame.image.load("TileSet/Stone_door.png").convert_alpha()
        self.StoneRoof = pygame.image.load("TileSet/StoneRoof.png").convert_alpha()
        self.ChestHighLight = pygame.image.load("TileSet/ChestHighLight.png").convert_alpha()
        self.Stick = pygame.image.load("TileSet/Stick.png").convert_alpha()
        self.StickHighLight = pygame.image.load("TileSet/StickHighLight.png").convert_alpha()
        self.Rock = pygame.image.load("TileSet/SmallRocks.png").convert_alpha()
        self.RockHighLight = pygame.image.load("TileSet/SmallRocksHighLight.png").convert_alpha()
        self.ChestInventory = pygame.image.load("TileSet/ChestInventory.png").convert_alpha()
        self.cHEST = pygame.image.load("TileSet/Chest.png").convert_alpha()
        self.Campfire = pygame.image.load("TileSet/CampFire.png").convert_alpha()
        self.WorkBench = pygame.image.load("TileSet/WorkBench.png").convert_alpha()
        self.WorkBenchLight = pygame.image.load("TileSet/WorkBenchLight.png").convert_alpha()
        self.IronOre = pygame.image.load("TileSet/IronOre.png").convert_alpha() 
        self.IronOreMarked = pygame.image.load("TileSet/IronOreMarked.png").convert_alpha() 
        self.IronOreHit = pygame.image.load("TileSet/IronOreHit.png").convert_alpha()
        self.Furnace = pygame.image.load("TileSet/Furnace.png").convert_alpha()
        self.FurnaceMarked = pygame.image.load("TileSet/FurnaceMarked.png").convert_alpha()
        self.FarmBench = pygame.image.load("TileSet/FarmersBench.png").convert_alpha()
        self.FarmBenchMarked = pygame.image.load("TileSet/FarmersBenchMarked.png").convert_alpha()
        self.ChestSlot1 = pygame.Surface((int((self.ChestInventory.get_width() / 1.3)/ 5), int(self.ChestInventory.get_height() / 7)),pygame.SRCALPHA)
        slotW = int((self.ChestInventory.get_width() / 1.3) / 5)
        slotH = int(self.ChestInventory.get_height() / 7)
        self.ChestSlots = [pygame.Surface((slotW, slotH), pygame.SRCALPHA) for i in range(25)]
        self.ChestSlotPos = [(0, 0)] * 25    
        self.LastTriggeredTimer = 0
        self.LastTriggeredTimer2 = 0
        self.NearChest = False
        self.NearBed = False
        self.widthStoneTile = rng.randint(20, 40)
        self.heightStoneTile = rng.randint(20, 40)
        self.RandomStoneColumn = rng.randint(0, self.Width - self.widthStoneTile)
        self.RandomStoneRow = rng.randint(0, self.Height - self.heightStoneTile)
        self.CurrentBuild =  -2
        self.AlreadyLoaded = False
        self.lock = False
        self.Inventory = {}
        self.ChestInventoryItems = {}
        self.Inside = False
        self.WallImages = {
                15: self.WallUp,
                16: pygame.transform.rotate(self.WallUp, 90),
                17: pygame.transform.rotate(self.WallUp, 180),
                18: pygame.transform.rotate(self.WallUp, 270),
        }
        self.DoorImages = {
                        19: self.Door,
                        20: pygame.transform.rotate(self.Door, 90),
                        21: pygame.transform.rotate(self.Door, 180),
                        22: pygame.transform.rotate(self.Door, 270),
                }
        self.WallImagesStone = {
                23: self.StoneWall,
                24: pygame.transform.rotate(self.StoneWall, 90),
                25: pygame.transform.rotate(self.StoneWall, 180),
                26: pygame.transform.rotate(self.StoneWall, 270),
                        }
        self.StoneDoorImages = {
                27: self.StoneDoor,
                28: pygame.transform.rotate(self.StoneDoor, 90),
                29: pygame.transform.rotate(self.StoneDoor, 180),
                30: pygame.transform.rotate(self.StoneDoor, 270),
                        }
        self.ItemIcons = {
     "seed": pygame.image.load("TileSet/Seeds.png").convert_alpha() ,
     "Wood":  pygame.image.load("TileSet/Wood.png").convert_alpha(),
     "Stone": pygame.image.load("TileSet/Stone.png").convert_alpha(),
     "IronIngot": pygame.image.load("TileSet/IronBar.png").convert_alpha(),
     "Clock" : pygame.image.load("TileSet/Clock.png").convert_alpha(),
     "Pickaxe" : pygame.image.load("TileSet/Pickaxe.png").convert_alpha(),
     "Axe" : pygame.image.load("TileSet/Axe.png").convert_alpha(),
     "Tourch" : pygame.image.load("TileSet/Tourch.png").convert_alpha(),
     "Iron" : pygame.image.load("TileSet/IronIngot.png").convert_alpha(),
     "Hoe" : pygame.image.load("TileSet/Hoe.png").convert_alpha(),
     "PotatoSeeds" : pygame.image.load("TileSet/PotatoSeeds.png").convert_alpha(),
     "Meat" :pygame.image.load("TileSet/RawMeat.png").convert_alpha(),
     "CookedMeat" :pygame.image.load("TileSet/CookedMeat.png").convert_alpha(),
     "Potato": pygame.image.load("TileSet/Potato.png").convert_alpha(),
     "Bucket" :pygame.image.load("TileSet/BucketEmpty.png").convert_alpha(),
      "Pork" : pygame.image.load("TileSet/Pork.png").convert_alpha(),
     "CookedPork" :pygame.image.load("TileSet/CookedPork.png").convert_alpha(),
     "Hay" : pygame.image.load("TileSet/Hay.png").convert_alpha(),
     "HaySeeds" : pygame.image.load("TileSet/HaySeeds.png").convert_alpha(),
     "Bread" :pygame.image.load("TileSet/Bread.png").convert_alpha() ,
     "Map" :pygame.image.load("TileSet/Map.png").convert_alpha(),
      "Papper" : pygame.image.load("TileSet/Papper.png").convert_alpha() ,
      "ZombieFlesh" :pygame.image.load("TileSet/Flesh.png").convert_alpha()    
     }
        self.WallHitboxes = {wall_id: image.get_bounding_rect()for wall_id, image in {**self.WallImages, **self.WallImagesStone}.items()}
        self.MiniMapList = []
        self.MiniMap = pygame.Surface((self.Width* MiniTileSize[0] ,self.Height* MiniTileSize[1] ),pygame.SRCALPHA)
        # MiniMap Images
        self.MiniGrass1 =  pygame.image.load("TileSet/MiniMap/MiniGrass.png").convert_alpha()
        self.MiniGrass2 =  pygame.image.load("TileSet/MiniMap/MiniGrass2.png").convert_alpha()
        self.MiniWater =  pygame.image.load("TileSet/MiniMap/MiniWater.png").convert_alpha()
        self.MiniFlowersW =  pygame.image.load("TileSet/MiniMap/MiniFlowers.png").convert_alpha()
        self.MiniFlowersB = pygame.image.load("TileSet/MiniMap/MiniFlowersB.png").convert_alpha()
        self.MiniSeed  = pygame.image.load("TileSet/MiniMap/MiniSeed.png").convert_alpha()
        self.MiniTreeUP = pygame.image.load("TileSet/MiniMap/MiniTreeUp.png").convert_alpha()
        self.MiniTreeDown = pygame.image.load("TileSet/MiniMap/MiniTreeDown.png").convert_alpha()
        self.MiniFloorWood = pygame.image.load("TileSet/MiniMap/MiniWoodFloors.png").convert_alpha()
        self.MiniRoof = pygame.image.load("TileSet/MiniMap/MiniWoodRoofs.png").convert_alpha()
        self.MiniStoneTile = pygame.image.load("TileSet/MiniMap/MiniStoneTiles.png").convert_alpha()
        self.MiniStone = pygame.image.load("TileSet/MiniMap/MiniRock.png").convert_alpha()
        self.MiniStoneFloor = pygame.image.load("TileSet/MiniMap/MiniStoneFloor.png").convert_alpha()
        self.MiniStoneRoof = pygame.image.load("TileSet/MiniMap/MiniRoof.png").convert_alpha()
        self.MiniChest = pygame.image.load("TileSet/MiniMap/MiniChest.png").convert_alpha()
        self.MiniStick = pygame.image.load("TileSet/MiniMap/MiniStick.png").convert_alpha()
        self.MiniRock = pygame.image.load("TileSet/MiniMap/MiniRockSmall.png").convert_alpha()
        self.MiniPlayer = pygame.image.load("TileSet/MiniMap/MiniPlayer.png").convert_alpha()
        self.MiniPlayerGreen = pygame.image.load("TileSet/MiniMap/MiniPlayerGreen.png").convert_alpha()
        self.MiniPlayerBlue = pygame.image.load("TileSet/MiniMap/MiniPlayerBlue.png").convert_alpha()
        self.MiniPlayerRed = pygame.image.load("TileSet/MiniMap/MiniPlayerRed.png").convert_alpha()
        self.MiniCampFire = pygame.image.load("TileSet/MiniMap/FirePlace.png").convert_alpha()
        self.MiniIron = pygame.image.load("TileSet/MiniMap/MiniIron.png").convert_alpha()
        self.MiniTable = pygame.image.load("TileSet/MiniMap/CraftMini.png").convert_alpha()
        self.MiniFurnace = pygame.image.load("TileSet/MiniMap/76767.png").convert_alpha()
        self.MiniBedDown = pygame.image.load("TileSet/MiniMap/MiniBedDown.png")
        self.MiniBedUp =pygame.image.load("TileSet/MiniMap/MiniBedUp.png")
        self.MiniCow = pygame.image.load("TileSet/MiniMap/MiniCow.png")
        self.MiniPig = pygame.image.load("TileSet/MiniMap/Pig.png")

        self.Dirt = pygame.image.load("TileSet/Dirt.png")

        self.BedDownLight = pygame.image.load("TileSet/BedDownSelected.png").convert_alpha()
        self.BedUpLight = pygame.image.load("TileSet/BedUpSelected.png").convert_alpha()
        
        self.TreeHitUp = pygame.image.load("TileSet/TreeUpHit.png").convert_alpha()
        self.TreeHitDown = pygame.image.load("TileSet/HitTreeDown.png").convert_alpha()
        self.StoneHit = pygame.image.load("TileSet/StoneHit.png").convert_alpha()

        self.CropDry = pygame.image.load("TileSet/CropLand.png").convert_alpha()
        self.CropWet = pygame.image.load("TileSet/WateredLand.png").convert_alpha()
        
        self.MaterialChestList = {}
        self.x = screen.get_width() - self.MiniMap.get_width() - 20
        self.y = self.MiniMap.get_height() // 9
        self.Regenerate()
        
        self.health = 3 
        self.TreesHealth = {}
        self.Hit = False
        self.HitDuration = 100

        self.StoneHealth = {}
        self.HitStone = False
        self.HitIron = False
        self.HitStoneDuration = 100
        self.CloseTOCrafting = False
        self.CloseTOFarmerBench = False
        self.CloseTOMapBench = False

        self.FurnaceMaterial = {}
        self.FurnaceFuel = {}
        self.FurnaceProduct = {}

        self.Recipes = {"Pickaxe": {"Wood": 25,"Stone": 30}, "Axe": {"Wood": 25,"Stone": 25} , "Tourch": {"Wood": 10 , "Stone": 3} , "Clock" : {"IronIngot": 20} , "Bucket" : {"IronIngot" : 30 , "Stone" : 10}}
        self.FarmRecipes = {"Hoe": {"Wood": 20,"IronIngot": 10},"PotatoSeeds" : {"seed" : 2 } , "HaySeeds" : {"seed" : 2}}
        self.MapRecipes = {"Papper": {"Hay": 15},"Map" : {"Papper" : 10 } }

     def Regenerate(self):
         self.widthStoneTile = rng.randint(20, 40)
         self.heightStoneTile = rng.randint(20, 40)
         self.RandomStoneColumn = rng.randint(0, self.Width - self.widthStoneTile)
         self.RandomStoneRow = rng.randint(0, self.Height - self.heightStoneTile)
         self.WaterPositions = {}
         self.TileList.clear()
         self.TileListLayer2.clear()
         self.TileListLayer3.clear()
         self.TreesHealth = {}
         self.Generate_random()
         self.GenerateLayer2()
         self.GenerateLayer3()
         self.LoadMiniMap()
         self.GrowAll()
         
     def Generate_random(self):
              for i in range(self.Height):
                  rows = []
                  for q in range(self.Width) :
                      que  = rng.randint(0, 7)
                      if que == 5:
                         rows.append(0)
                      elif que == 6:
                         qusing = rng.randint(1, 9)
                         if qusing == 1:
                             rows.append(6)
                         else :
                             rows.append(0)
                      elif que == 7:
                            qusing = rng.randint(1, 9)
                            if qusing == 1:
                                rows.append(7)
                            else :
                                rows.append(0)
                      elif que == 4:
                         qus = rng.randint(1, 15)
                         if qus == 1:
                             if i > 0 and self.TileList[i - 1][q] in (5, self.Height, 100, -1):
                                 rows.append(0)
                             else:
                                 rows.append(5)
                         else:
                             rows.append(0)
                      else:
                         rows.append(que)
                  self.TileList.append(rows)
    
     def GenerateLayer2(self):
        for i in range(self.Height):
            rows = []
            for q in range(self.Width) :
                rows.append(0)
            self.TileListLayer2.append(rows)
     
     def GenerateLayer3(self):
             for i in range(self.Height):
                 rows = []
                 for q in range(self.Width) :
                     rows.append(0)
                 self.TileListLayer3.append(rows)

     def GenerateWater(self,screen, camera , small, WaterID):
         if not small:
             width = self.waterSizeX
             height = self.waterSizeY
         else:
             width = self.waterSizeSmollX
             height = self.waterSizeSmoolY


         # Generate position only once per lake
         if not hasattr(self, "WaterPositions"):
             self.WaterPositions = {}
         if WaterID not in self.WaterPositions:
             RandomColumn = rng.randint(0, self.Width - width)
             RandomRow = rng.randint(0, self.Height - height)
             self.WaterPositions[WaterID] = (RandomColumn, RandomRow)
         RandomColumn, RandomRow = self.WaterPositions[WaterID]

         x = RandomColumn * TileSize[0]
         y = RandomRow * TileSize[1]
         startingX = x
         centerX = width / 2
         centerY = height / 2

         ValueAsATileBeing = min(width, height) / 2

         for q in range(height):
             for i in range(width):
                 distance = math.sqrt((i - centerX) ** 2 +(q - centerY) ** 2)
                
                 if distance < ValueAsATileBeing:
                     xList = int(x/64)
                     yList = int(y/64)
                     if (self.TileList[yList][xList] != 100 and (yList + 1 >= len(self.TileList) or self.TileList[yList + 1][xList] != 5)):
                        screen.blit(self.Water,(x - camera.offset.x,y - camera.offset.y))
                        self.TileList[yList][xList] = -1
                 x += TileSize[0]
             y += TileSize[1]
             x = startingX

     def GrowAll(self):
      for y, row in enumerate(self.TileList):
            for x, tile in enumerate(row):
                if tile == 5:
                    if y > 0 and not self.TileList[y - 1][x] == -1 :
                        self.TreesHealth[(x, y)] = 3
                        self.TileList[y][x] = 10
                        self.TileList[y - 1][x] = 11
    
     def AddItem(self, item, amount=1):
        self.Inventory[item] = self.Inventory.get(item, 0) + amount

     def AddItemToChest(self, item, amount=1):
            self.ChestInventoryItems[item] = self.ChestInventoryItems.get(item, 0) + amount
     
     def AddItemToFurnaceMat(self, item, amount=1):
                 self.FurnaceMaterial[item] = self.FurnaceMaterial.get(item, 0) + amount
     
     def AddItemToFurnaceFuel(self, item, amount=1):
                      self.FurnaceFuel[item] = self.FurnaceFuel.get(item, 0) + amount
     
     def AddItemToFurnaceResult(self, item, amount=1):
            self.FurnaceProduct[item] = self.FurnaceProduct.get(item, 0) + amount

     def HasItem(self, item, amount=1):
            return self.Inventory.get(item, 0) >= amount
     
     def HasFuel(self, item, amount=1):
                 return self.FurnaceFuel.get(item, 0) >= amount
     
     def HasMaterial(self, item, amount=1):
                      return self.FurnaceMaterial.get(item, 0) >= amount

     def ExchangeToChest(self, item, amount=1):
         if amount > 0 and self.RemoveItem(item, amount):
            self.AddItemToChest(item, amount)
            print(self.ChestInventoryItems)
    
     def ExchangeToInventory(self, item, amount=1):
              if amount > 0 and self.RemoveItemChest(item, amount):
                 self.AddItem(item, amount)
     
     def ExchangeToFurnaceMat(self, item, amount=1):
              if amount > 0 and self.RemoveItem(item, amount):
                 self.AddItemToFurnaceMat(item, amount)
     
     def ExchangeToFurnaceFuel(self, item, amount=1):
                   if amount > 0 and self.RemoveItem(item, amount):
                      self.AddItemToFurnaceFuel(item, amount)

     def ExchangeToInventoryMat(self, item, amount=1):
                   if amount > 0 and self.RemoveMaterial(item, amount):
                      self.AddItem(item, amount)

     def ExchangeToInventoryFuel(self, item, amount=1):
                        if amount > 0 and self.RemoveFuel(item, amount):
                           self.AddItem(item, amount)

     def ExchangeToInventoryProduct(self, item, amount=1):
                             if amount > 0 and self.RemoveProduct(item, amount):
                                self.AddItem(item, amount)
            
     def RemoveItem(self, item, amount=1):
      if self.Inventory.get(item, 0) >= amount:
        self.Inventory[item] -= amount
        if self.Inventory[item] == 0:
            del self.Inventory[item]
        return True
      return False

     def RemoveFuel(self, item, amount=1):
           if self.FurnaceFuel.get(item, 0) >= amount:
             self.FurnaceFuel[item] -= amount
             if self.FurnaceFuel[item] == 0:
                 del self.FurnaceFuel[item]
             return True
           return False

     def RemoveMaterial(self, item, amount=1):
                if self.FurnaceMaterial.get(item, 0) >= amount:
                  self.FurnaceMaterial[item] -= amount
                  if self.FurnaceMaterial[item] == 0:
                      del self.FurnaceMaterial[item]
                  return True
                return False

     def RemoveProduct(self, item, amount=1):
                     if self.FurnaceProduct.get(item, 0) >= amount:
                       self.FurnaceProduct[item] -= amount
                       if self.FurnaceProduct[item] == 0:
                           del self.FurnaceProduct[item]
                       return True
                     return False
    
     def RemoveItemChest(self, item, amount=1):
           if self.ChestInventoryItems.get(item, 0) >= amount:
             self.ChestInventoryItems[item] -= amount
             if self.ChestInventoryItems[item] == 0:
                 del self.ChestInventoryItems[item]
             return True
           return False
        
     def Load(self, screen , camera):
              x0, y0, x1, y1 = self.VisibleRange(camera, screen)
              CurrentTile = [0,0]
              CurrentImage = None
              for y, i in enumerate(self.TileList):
                 if y < y0 or y >= y1:                                 
                    CurrentTile[1] += 64                              
                    continue 
                 for x, q in enumerate(i):
                      if x < x0 or x >= x1:                            
                        CurrentTile[0] += 64                        
                        continue
                      if q == -20 :
                           CurrentImage = self.Dirt
                      if q == -1 :
                          CurrentImage = self.Water
                      if q == -10:
                          CurrentImage = self.CropDry
                      if q == -11:
                           CurrentImage = self.CropWet
                      if q == -12:
                            CurrentImage = self.CropPotatoDry
                      if q == -13:
                            CurrentImage = self.CropPotatoWet
                      if q == -14:
                            CurrentImage = self.PotatoGrown
                      if q == -15:
                           CurrentImage = self.CropHayDry
                      if q == -16:
                            CurrentImage = self.CropHayWet
                      if q == -17:
                            CurrentImage = self.HayGrown
                      if q == 0 :
                          CurrentImage = self.Grass1
                      if q == 1 :
                          CurrentImage = self.Grass2
                      if q == 2 :
                          CurrentImage = self.FlowersW
                      if q == 3 :
                          CurrentImage = self.FlowersB
                      if q == 5 :
                          if y == 0 or self.TileList[y - 1][x] == -1 or self.TileList[y - 1][x] == 5 or self.TileList[y][x] == -1:
                              q = 1
                              CurrentImage = self.Grass1
                          else:
                              CurrentImage = self.Seed
                      if q == 6 :
                          CurrentImage = self.Stick
                      if q == 7:
                          CurrentImage = self.Rock
                      if q == 8:
                          CurrentImage = self.StickHighLight
                      if q == 9:
                          CurrentImage = self.RockHighLight
                      if q == 10 :
                          CurrentImage = self.TreeDown
                      if q == 11 :
                          CurrentImage = self.TreeUP
                      if q == 12:
                            if self.Hit and pygame.time.get_ticks() - self.HitTimer < self.HitDuration:
                                CurrentImage = self.TreeHitDown
                            else:
                                CurrentImage = self.TreeDownlight
                      if q == 13:
                            if self.Hit and pygame.time.get_ticks() - self.HitTimer < self.HitDuration:
                                CurrentImage = self.TreeHitUp
                            else:
                                CurrentImage = self.TreeUPlight
                      if q == 14:
                          CurrentImage = self.FloorWood
                      if q == 31 :
                          CurrentImage = self.StoneFloor   
                      if q == 100:
                            CurrentImage = self.StoneTile
                      screen.blit(CurrentImage, (CurrentTile[0]- camera.offset.x ,CurrentTile[1]- camera.offset.y ))
                      CurrentTile[0] += 64 
                 CurrentTile[1] += 64
                 CurrentTile[0] = 0
     
     def CheckCowTile(self, Cow, WantedX , WantedY):
              if not (0 <= WantedX < self.Map_Width and 0 <= WantedY < self.Map_Height):
                    return "Wall"
              StartX = int(Cow.pos.x // 64)
              Xother = int((Cow.pos.x + Cow.width - 1) // 64)
              StartY = int(Cow.pos.y // 64)
              Yother = int((Cow.pos.y + Cow.height - 1) // 64)
              # is any part of the cow outside the map?
              if StartX < 0 or StartY < 0 or Xother >= self.Width or Yother >= self.Height:
                    return "Wall"
              PlayerRect = pygame.Rect(Cow.pos.x, Cow.pos.y, Cow.width, Cow.height)
              if self.TileList[WantedY//64][ WantedX//64] == -1:
                    return "Dont"
              for y in range(StartY, Yother + 1):
                  for x in range(StartX, Xother + 1):
                     self.Cowx = x
                     self.Cowy = y
                     wall_id = self.TileListLayer2[y][x]
                     if y < 0 or x < 0 or y >= self.Height or x >= self.Width:
                          return "Wall"
                     if wall_id in self.WallHitboxes:
                         box = self.WallHitboxes[wall_id].move(x * 64, y * 64)
                         if PlayerRect.colliderect(box):
                             return "Wall"
                     if self.TileList[y][x] == 10 or self.TileList[y][x] == 11 or  self.TileList[y][x] == 12 or self.TileList[y][x] == 13:
                         return "Tree"
                     if self.TileList[y][x] == -1:
                         return "Water"
                     if self.TileListLayer2[y][x] == 101 or self.TileListLayer2[y][x] == 102 :
                         return "Stone"
                     if self.TileListLayer2[y][x] == 40 or self.TileListLayer2[y][x] == 41 :
                         return "Chest"
                     if self.TileListLayer2[y][x] == 42 :
                         return "Camp"
                     if self.TileListLayer2[y][x] == 43 or self.TileListLayer2[y][x] == 44 :
                         return "Table"
                     if self.TileListLayer2[y][x] == 103 or self.TileListLayer2[y][x] == 104 :
                         return "Iron"
                     if self.TileListLayer3[y][x] == 30 or self.TileListLayer3[y][x] == 34:
                         self.Inside = True
                     if self.TileListLayer2[y][x] == 50 or self.TileListLayer2[y][x] == 51 or  self.TileListLayer2[y][x] == 52 or self.TileListLayer2[y][x] == 53:
                          return "Bed"
                     else:
                         self.Inside = False
              return False
     
     def CheckTile(self, player):
         StartX = int(player.pos.x // 64)
         Xother = int((player.pos.x + player.width - 1) // 64)
         StartY = int(player.pos.y // 64)
         Yother = int((player.pos.y + player.height - 1) // 64)
         PlayerRect = pygame.Rect(player.pos.x, player.pos.y, player.width, player.height)
         for y in range(StartY, Yother + 1):
             for x in range(StartX, Xother + 1):
                self.positionx = x
                self.positiony = y
                wall_id = self.TileListLayer2[y][x]
                if wall_id in self.WallHitboxes:
                    box = self.WallHitboxes[wall_id].move(x * 64, y * 64)
                    if PlayerRect.colliderect(box):
                        return "Wall"
                if self.TileList[y][x] == 10 or self.TileList[y][x] == 11 or  self.TileList[y][x] == 12 or self.TileList[y][x] == 13:
                    return "Tree"
                if self.TileList[y][x] == -1:
                    return "Water"
                if self.TileListLayer2[y][x] == 101 or self.TileListLayer2[y][x] == 102 :
                    return "Stone"
                if self.TileListLayer2[y][x] == 40 or self.TileListLayer2[y][x] == 41 :
                    return "Chest"
                if self.TileListLayer2[y][x] == 42 :
                    return "Camp"
                if self.TileListLayer2[y][x] == 43 or self.TileListLayer2[y][x] == 44 :
                    return "Table"
                if self.TileListLayer2[y][x] == 103 or self.TileListLayer2[y][x] == 104 :
                    return "Iron"
                if self.TileListLayer3[y][x] == 30 or self.TileListLayer3[y][x] == 34:
                    self.Inside = True
                if self.TileListLayer2[y][x] == 50 or self.TileListLayer2[y][x] == 51 or  self.TileListLayer2[y][x] == 52 or self.TileListLayer2[y][x] == 53:
                     return "Bed"
                if self.TileListLayer2[y][x] == 60 or self.TileListLayer2[y][x] == 61:
                     return "FarmBench"
                if self.TileListLayer2[y][x] == 45 or self.TileListLayer2[y][x] == 46:
                     return "Furnace"
                if self.TileListLayer2[y][x] == 80 or self.TileListLayer2[y][x] == 81:
                     return "Map"
                else:
                    self.Inside = False
                    
         return False
     
     def CheckClose(self, pos):
        Timer = pygame.time.get_ticks()
        sec = Timer/ 1000
        if sec >= self.LastTriggeredTimer2:
            self.LastTriggeredTimer2 = sec + 0.1
            self.DistanceHighLight = 30000
            Chest = False
            closest = None
            Stone = False
            Stick = False
            cobble = False
            Table = False
            Iron = False
            Furnace = False
            Bed = False
            FarmBench = False
            MapTable = False
            player_pos = pygame.math.Vector2(pos)
            px, py = int(pos[0] // 64), int(pos[1] // 64)
            R = 5
            for y in range(max(0, py - R), min(self.Height, py + R + 1)):
                for x in range(max(0, px - R), min(self.Width, px + R + 1)):
                    tile = self.TileList[y][x]
                    if tile == 10 or tile == 12 :
                        self.TileList[y][x] = 10
                        self.TileList[y - 1][x] = 11
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight :
                            Stone = False
                            Chest = False
                            cobble = False
                            Stick = False
                            Table = False
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 101 or self.TileListLayer2[y][x] == 102 :
                        self.TileListLayer2[y][x] = 101
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Stone = True
                            cobble = False
                            Chest = False
                            Stick = False
                            Table = False
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 40 or self.TileListLayer2[y][x] == 41 :
                        self.TileListLayer2[y][x] = 40
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Chest = True
                            cobble = False
                            Stone = False
                            Stick = False
                            Table = False
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileList[y][x] == 6 or self.TileList[y][x] == 8 :
                        self.TileList[y][x] = 6
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Chest = False
                            cobble = False
                            Stone = False
                            Stick = True
                            Table = False
                            cobble = False
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileList[y][x] == 7 or self.TileList[y][x] == 9 :
                        self.TileList[y][x] = 7
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Chest = False
                            Stone = False
                            Stick = False
                            cobble = True
                            Table = False
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 43 or self.TileListLayer2[y][x] == 44 :
                        self.TileListLayer2[y][x] = 43
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Chest = False
                            Stone = False
                            Stick = False
                            cobble = False
                            Table = True
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.CloseTOCrafting = True
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 103 or self.TileListLayer2[y][x] == 104 :
                        self.TileListLayer2[y][x] = 103
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Chest = False
                            Stone = False
                            Stick = False
                            cobble = False
                            Table = False
                            Iron = True
                            Furnace = False
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 45 or self.TileListLayer2[y][x] == 46 :
                        self.TileListLayer2[y][x] = 45
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight:
                            Chest = False
                            Stone = False
                            Stick = False
                            cobble = False
                            Table = False
                            Iron = False
                            Furnace = True
                            Bed = False
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            self.CloseTOFurnace = True
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 50 or self.TileListLayer2[y][x] == 52 :
                        self.TileListLayer2[y][x] = 50
                        self.TileListLayer2[y - 1][x] = 51
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight :
                            Stone = False
                            Chest = False
                            cobble = False
                            Stick = False
                            Table = False
                            Iron = False
                            Furnace = False
                            Bed = True
                            FarmBench = False
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 60 or self.TileListLayer2[y][x] == 61 :
                        self.TileListLayer2[y][x] = 60
                        dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                        if dist < self.DistanceHighLight :
                            Stone = False
                            Chest = False
                            cobble = False
                            Stick = False
                            Table = False
                            Iron = False
                            Furnace = False
                            Bed = False
                            FarmBench = True
                            MapTable = False
                            self.DistanceHighLight = dist
                            closest = (x, y)
                    if self.TileListLayer2[y][x] == 80 or self.TileListLayer2[y][x] == 81 :
                            self.TileListLayer2[y][x] = 80
                            dist = player_pos.distance_squared_to(pygame.math.Vector2(x * 64, y * 64))
                            if dist < self.DistanceHighLight :
                                Stone = False
                                Chest = False
                                cobble = False
                                Stick = False
                                Table = False
                                Iron = False
                                Furnace = False
                                Bed = False
                                FarmBench = False
                                MapTable = True
                                self.DistanceHighLight = dist
                                closest = (x, y)
            if closest:
                if Stone:
                    self.CloseTOFurnace = False
                    self.CloseTOCrafting = False
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileListLayer2[y][x] = 102
                    self.NearChest = False
                    self.NearBed = False
                    self.ViewingChest = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif Chest:
                    self.CloseTOFurnace = False
                    self.CloseTOCrafting = False
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileListLayer2[y][x] = 41
                    self.NearChest = True
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif Stick:
                    self.CloseTOFurnace = False
                    self.CloseTOCrafting = False
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileList[y][x] = 8
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif cobble :
                    self.CloseTOFurnace = False
                    self.CloseTOCrafting = False
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileList[y][x] = 9
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif Table :
                    self.CloseTOFurnace = False
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileListLayer2[y][x] = 44
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif Iron :
                    self.CloseTOFurnace = False
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileListLayer2[y][x] = 104
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif Furnace:
                    x, y = closest
                    self.CloseTOFarmerBench = False 
                    self.TileListLayer2[y][x] = 46
                    self.NearChest = False 
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOMapBench = False
                elif Bed:
                    self.CloseTOFarmerBench = False 
                    x, y = closest
                    self.TileListLayer2[y][x] = 52
                    self.TileListLayer2[y - 1][x] = 53
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = True
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif FarmBench:
                    self.CloseTOFarmerBench = True
                    x, y = closest
                    self.TileListLayer2[y][x] = 61
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = False
                elif MapTable:
                    self.CloseTOFarmerBench = False
                    x, y = closest
                    self.TileListLayer2[y][x] = 81
                    self.NearChest = False
                    self.ViewingChest = False
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOMapBench = True
                else:
                    self.CloseTOFarmerBench = False 
                    self.NearBed = False
                    self.CloseTOFurnace = False
                    self.CloseTOCrafting = False
                    x, y = closest
                    self.TileList[y][x] = 12
                    self.TileList[y - 1][x] = 13
                    self.NearChest = False
                    self.ViewingChest = False
                    self.CloseTOMapBench = False
            else:
                self.CloseTOFurnace = False
                self.CloseTOCrafting = False
                self.NearChest = False
                self.ViewingChest = False
                self.CloseTOFarmerBench = False  
                self.NearBed = False 
                self.CloseTOMapBench = False
    
     def GrowNow(self):
         for y, row in enumerate(self.TileList):
                         for x, tile in enumerate(row):
                             if tile == 5:
                                 Chance = rng.randint(1, 4)
                                 if Chance == 2:
                                     self.TreesHealth[(x, y)] = self.health
                                     self.TileList[y][x] = 10
                                     self.TileList[y - 1][x] = 11
                             if tile == 100:
                                 Chance = rng.randint(1, 15)
                                 if Chance == 2:
                                     self.StoneHealth[(x,y)] = self.health
                                     self.TileListLayer2[y][x] = 101
                                     ChanceIRON = rng.randint(1, 7)
                                     if ChanceIRON == 2:
                                        self.TileListLayer2[y][x] = 103
                                        self.StoneHealth[(x,y)] = self.health
     
     def Grow(self):
         Timer = pygame.time.get_ticks()
         sec = Timer/ 1000
         if sec >= self.LastTriggered:
             self.LastTriggered = sec + 30
             for y, row in enumerate(self.TileList):
                for x, tile in enumerate(row):
                    que  = rng.randint(0, 100)
                    if que == 1 :
                        quing  = rng.randint(0, 1)
                        if quing == 0:
                            if self.TileList[y][x] in (0 , 1 , 2 ,3):
                                self.TileList[y][x] = 6
                        if quing == 1:
                            if self.TileList[y][x] in (0 , 1 , 2 ,3):
                                self.TileList[y][x] = 7
                    
                    if tile == 5:
                        Chance = rng.randint(1, 4)
                        if Chance == 2:
                            self.TreesHealth[(x, y)] = self.health
                            self.TileList[y][x] = 10
                            self.TileList[y - 1][x] = 11
                    
                    if tile == -20:
                         self.TileList[y][x] = 1
                    
                    if tile == 100:
                        Chance = rng.randint(1, 45)
                        if Chance == 2:
                            self.StoneHealth[(x,y)] = self.health
                            self.TileListLayer2[y][x] = 101
                            ChanceIRON = rng.randint(1, 7)
                            if ChanceIRON == 2:
                                self.TileListLayer2[y][x] = 103
                                self.StoneHealth[(x,y)] = self.health
                   
                    if tile == -13 :
                         self.TileList[y][x] = -14

                    if tile == -16 :
                        self.TileList[y][x] = -17
                                                      
     def CutDown(self):
            for y, row in enumerate(self.TileList):
                for x, tile in enumerate(row):
                    if tile == 12 :
                        self.TreesHealth[(x, y)] -= 1
                        self.Hit = True
                        self.HitTimer = pygame.time.get_ticks()
                        if self.TreesHealth[(x, y)] == 0 :
                            self.TileList[y][x] = 1
                            self.TileList[y - 1][x] = 1
                            randomWood = rng.randint(1, 3)
                            randomSeeds = rng.randint(1, 4)
                            self.AddItem("seed" , randomSeeds)
                            self.AddItem("Wood" , randomWood)
                            del self.TreesHealth[(x, y)]
                            self.Hit = False
     
     def PickUp(self):
             for y, row in enumerate(self.TileList):
                 for x, tile in enumerate(row):
                     if tile == 9 or tile == 8 :
                         self.TileList[y][x] = 1
                         if tile == 8:
                            self.AddItem("Wood")
                         if tile == 9:
                            self.AddItem("Stone")      
          
     def Plant(self , player):
         x = int(player.pos.x // 64)
         Xother = int((player.pos.x + player.width - 1) // 64)
         y = int(player.pos.y // 64)
         Yother = int((player.pos.y + player.height - 1) // 64)
         for y in range(y , Yother + 1):
            for x in range(x,Xother + 1):
                if self.HasItem("seed") and self.TileList[y][x] != 5 and self.TileList[y-1][x] != 5 and self.TileList[y+1][x] != 5 and self.TileList[y-1][x] != 14 and self.TileList[y][x] != 14 and self.TileList[y][x] != 100 and self.TileList[y -1][x] != 100:
                    self.TileList[y][x] = 5
                    self.RemoveItem("seed")
     
     def draw_CurrentSelected(self ,screen , colour , camera):
        CurrentImage = None
        CurrentImage2 = None
        mouseX, mouseY = pygame.mouse.get_pos()
        tileX = int((mouseX + camera.offset.x) // 64)
        tileY = int((mouseY + camera.offset.y) // 64)
        if self.CurrentBuild != 50:
            rect = (tileX * 64 - camera.offset.x, tileY * 64 - camera.offset.y, 64, 64)
        else:
            rect = (tileX * 64 - camera.offset.x,tileY * 64 - camera.offset.y - 64,64,128)
        pygame.draw.rect(screen, colour, rect, 2)
        if self.CurrentBuild == -2:
            pygame.draw.rect(screen, (255,0,0), rect, 2)
        elif self.CurrentBuild == 14:
            CurrentImage = self.FloorWood
        elif self.CurrentBuild == 15:
             CurrentImage = self.WallImages[15 + self.WallRotation // 90]
        elif self.CurrentBuild == 19:
            CurrentImage = self.DoorImages[19 + self.WallRotation // 90]
        elif self.CurrentBuild == 30:
            CurrentImage =  self.Roof
        elif self.CurrentBuild == 31:
            CurrentImage =  self.StoneFloor
        elif self.CurrentBuild == 32:
              CurrentImage = self.WallImagesStone[23 + self.WallRotation // 90]
        elif self.CurrentBuild == 33:
              CurrentImage = self.StoneDoorImages[27 + self.WallRotation // 90]
        elif self.CurrentBuild == 34:
              CurrentImage = self.StoneRoof
        elif self.CurrentBuild == 40 :
              CurrentImage = self.cHEST
        elif self.CurrentBuild == 42:
              CurrentImage = self.Campfire
        elif self.CurrentBuild == 43:
              CurrentImage = self.WorkBench
        elif self.CurrentBuild == 44:
              CurrentImage = self.Furnace
        elif self.CurrentBuild == 50:
             CurrentImage = self.BedDown
             CurrentImage2 = self.BedUp
        elif self.CurrentBuild == 60:
            CurrentImage = self.FarmBench
        elif self.CurrentBuild == 80 :
            CurrentImage = self.MapBench
        if not self.CurrentBuild == -2:
            Preview = CurrentImage.copy()
            Preview.set_alpha(120)
            if self.CurrentBuild == 50 :
                Preview2 = CurrentImage2.copy()
                Preview2.set_alpha(120)
            if self.CurrentBuild != 50:
                screen.blit(Preview,(tileX * 64 - camera.offset.x,tileY * 64 - camera.offset.y))
            else:
                 screen.blit(Preview,(tileX * 64 - camera.offset.x,tileY * 64 - camera.offset.y))
                 screen.blit(Preview2,(tileX * 64 - camera.offset.x,((tileY * 64) - 64) - camera.offset.y))

     def PlaceBuild(self,camera):
         if self.IsMouseOverGui():
            return
         if self.CurrentBuild in (14 , 15 , 16 , 19 , 30,43 ) :
             if not self.HasItem("Wood")  or self.CurrentBuild == -2:
                 return
         if self.CurrentBuild in (34,33,32,31,43) :
             if not self.HasItem("Stone"):
                return
         if self.CurrentBuild == 42 :
             if not self.HasItem("Stone"):
                 return
             if not self.HasItem("Wood", 15):
                 return
         if self.CurrentBuild == 40 :
             if not self.HasItem("Wood", 10):
                 return
             if not self.HasItem("Stone", 5):
                 return
         if self.CurrentBuild == 44 :
             if not self.HasItem("Wood", 10):
                 return
             if not self.HasItem("Stone", 50):
                 return
         if self.CurrentBuild == 50:
             if not self.HasItem("Wood" , 30):
                 return  
             if not self.HasItem("Stone" , 10):
                 return
         if self.CurrentBuild == 60 :
                     if not self.HasItem("Wood", 15):
                         return
                     if not self.HasItem("Stone", 1):
                         return
                     if not self.HasItem("seed", 1):
                         return
         #if self.CurrentBuild == 80 :
                #if not self.HasItem("Wood", 15):
                    #return
                #if not self.HasItem("Stone", 10):
                    #return
                #if not self.HasItem("IronIngot", 5):
                    #return
         mouseX, mouseY = pygame.mouse.get_pos()
         tileX = int((mouseX + camera.offset.x) // 64)
         tileY = int((mouseY + camera.offset.y) // 64)
         if self.TileList[tileY][tileX] in (-1 , 5 , 10 , 11, 12 ,13) or self.CurrentBuild == 14 and self.TileList[tileY][tileX] ==14 :
             return
         if self.CurrentBuild == 14 : 
            self.TileList[tileY][tileX] = self.CurrentBuild
         elif self.CurrentBuild == 15:
                self.TileListLayer2[tileY][tileX] = 15 + self.WallRotation // 90
         
         elif self.CurrentBuild == 19:
                if self.TileListLayer2[tileY-1][tileX] in (15,16,17,18 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY+1][tileX] in (15,16,17,18 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX -1] in (15,16,17,18 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX + 1] in (15,16,17,18 , 23 , 24 , 25, 26):
                      self.TileListLayer2[tileY][tileX] = 19 + self.WallRotation // 90
                else: 
                    return
         elif self.CurrentBuild == 30:
                if self.TileListLayer2[tileY-1][tileX] in (15,16,17,18 , 19,20 ,21 ,22, 23 , 24 , 25, 26 ) or self.TileListLayer2[tileY+1][tileX] in (15,16,17,18 , 19,20 ,21 ,22, 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX -1] in (15,16,17,18 , 19,20 ,21 ,22 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX + 1] in (15,16,17,18 , 19,20 ,21 ,22 , 23 , 24 , 25, 26) or self.TileListLayer3[tileY-1][tileX] == 30 or self.TileListLayer3[tileY+1][tileX] == 30 or self.TileListLayer2[tileY][tileX -1] == 30 or self.TileListLayer2[tileY][tileX + 1] == 30 or self.TileListLayer3[tileY-1][tileX] == 34 or self.TileListLayer3[tileY+1][tileX] == 34 or self.TileListLayer3[tileY][tileX -1] == 34 or self.TileListLayer3[tileY][tileX + 1] == 34:
                    self.TileListLayer3[tileY][tileX] = 30
                else: 
                    return
         elif self.CurrentBuild == 31:
             self.TileList[tileY][tileX] = 31
         elif self.CurrentBuild == 32:
                self.TileListLayer2[tileY][tileX] = 23 + self.WallRotation // 90
        
         elif self.CurrentBuild == 33:
                if self.TileListLayer2[tileY-1][tileX] in (15,16,17,18 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY+1][tileX] in (15,16,17,18 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX -1] in (15,16,17,18 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX + 1] in (15,16,17,18 , 23 , 24 , 25, 26):
                    self.TileListLayer2[tileY][tileX] = 27 + self.WallRotation // 90
                else: 
                    return
         elif self.CurrentBuild == 34:
             if self.TileListLayer2[tileY-1][tileX] in (15,16,17,18 , 19,20 ,21 ,22, 23 , 24 , 25, 26 ) or self.TileListLayer2[tileY+1][tileX] in (15,16,17,18 , 19,20 ,21 ,22, 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX -1] in (15,16,17,18 , 19,20 ,21 ,22 , 23 , 24 , 25, 26) or self.TileListLayer2[tileY][tileX + 1] in (15,16,17,18 , 19,20 ,21 ,22 , 23 , 24 , 25, 26) or self.TileListLayer3[tileY-1][tileX] == 30 or self.TileListLayer3[tileY+1][tileX] == 30 or self.TileListLayer2[tileY][tileX -1] == 30 or self.TileListLayer2[tileY][tileX + 1] == 30 or self.TileListLayer3[tileY-1][tileX] == 34 or self.TileListLayer3[tileY+1][tileX] == 34 or self.TileListLayer3[tileY][tileX -1] == 34 or self.TileListLayer3[tileY][tileX + 1] == 34:
                 self.TileListLayer3[tileY][tileX] = 34
             else: 
                    return
         elif self.CurrentBuild == 40 :
             if self.TileList[tileY][tileX] ==14 or self.TileList[tileY][tileX] == 31 :
                self.TileListLayer2[tileY][tileX] = 40
             else: 
                    return
         elif self.CurrentBuild == 42 :
                if self.TileList[tileY][tileX] == 0 or self.TileList[tileY][tileX] == 1 or self.TileList[tileY][tileX] == 2 or self.TileList[tileY][tileX] == 3  or self.TileList[tileY][tileX] == 4 :
                    self.TileListLayer2[tileY][tileX] = 42
                else: 
                    return
         elif self.CurrentBuild == 43 :
             if self.TileList[tileY][tileX] ==14 or self.TileList[tileY][tileX] == 31 :
                 self.TileListLayer2[tileY][tileX] = 43
             else: 
                    return
         elif self.CurrentBuild == 44 :
                self.TileListLayer2[tileY][tileX] = 45
         elif self.CurrentBuild == 50 :
                         self.TileListLayer2[tileY][tileX] = 50
                         self.TileListLayer2[tileY - 1][tileX] = 51
         elif self.CurrentBuild == 60 :
                self.TileListLayer2[tileY][tileX] = 60
         elif self.CurrentBuild == 80 :
                         self.TileListLayer2[tileY][tileX] = 80
        
         elif self.CurrentBuild == -2 :
             if self.TileList[tileY][tileX] in (14, 15, 16, 19, 30):
                self.AddItem("Wood")
             if self.TileListLayer2[tileY][tileX] in (14, 15, 16, 19, 30):
                self.AddItem("Wood")
             if self.TileList[tileY][tileX] in (31, 32, 33, 34):
                self.AddItem("Stone")
             if self.TileListLayer2[tileY][tileX] in (31, 32, 33, 34):
                self.AddItem("Stone")
             if self.TileListLayer2[tileY][tileX] == 40 :
                 self.AddItem("Wood" , 10)
                 self.AddItem("Stone" , 5)
             if self.TileListLayer2[tileY][tileX] == 42 :
                self.AddItem("Wood" , 15)
                self.AddItem("Stone" , 1)
             if self.TileListLayer2[tileY][tileX] == 44 :
                self.AddItem("Wood" , 10)
                self.AddItem("Stone" , 50)
             self.TileList[tileY][tileX] = 1
             self.TileListLayer2[tileY][tileX] = 0
             self.TileListLayer3[tileY][tileX] = 0 
        
         if self.CurrentBuild in (14 , 15 , 16 , 19 , 30 , 43) :
                    self.RemoveItem("Wood")
         if self.CurrentBuild in (31 , 32 , 33, 34 , 43) : 
                self.RemoveItem("Stone")
         if self.CurrentBuild == 40 :
                self.RemoveItem("Wood" , 10)
                self.RemoveItem("Stone" , 5)
         if self.CurrentBuild == 42 :
             self.RemoveItem("Stone")
             self.RemoveItem("Wood", 15)
         if self.CurrentBuild == 44 :
            self.RemoveItem("Wood", 10)
            self.RemoveItem("Stone", 50)
         if self.CurrentBuild == 50:
            self.RemoveItem("Wood", 30)
            self.RemoveItem("Stone", 10)
         if self.CurrentBuild == 44 :
             self.RemoveItem("Wood", 15)
             self.RemoveItem("Stone", 1)
             self.RemoveItem("seed", 1)
         if self.CurrentBuild == 80 :
                 self.RemoveItem("Wood", 15)
                 self.RemoveItem("Stone", 10)
                 self.RemoveItem("seed", 5)
  
     def LoadLayer2(self, camera, screen):
      x0, y0, x1, y1 = self.VisibleRange(camera, screen)
      CurrentImage = 0 
      for y, row in enumerate(self.TileListLayer2):
        if y < y0 or y >= y1:                             
            continue  
        for x, q in enumerate(row):
            if x < x0 or x >= x1:                         
                continue 
            if q == 0:
                continue
            if q == 101 :
                CurrentImage = self.Stone
            if q == 103 :
                CurrentImage = self.IronOre
            if q == 104 :
                if self.HitIron and pygame.time.get_ticks() - self.HitStoneTimer < self.HitStoneDuration:
                    CurrentImage = self.IronOreHit
                else:
                    CurrentImage = self.IronOreMarked
            if q == 102:
                if self.HitStone and pygame.time.get_ticks() - self.HitStoneTimer < self.HitStoneDuration:
                    CurrentImage = self.StoneHit
                else:
                    CurrentImage = self.Stonelight
            if q == 40 :
                 CurrentImage = self.cHEST
            if q == 41 :
                 CurrentImage = self.ChestHighLight
            if q == 42 :
                 CurrentImage = self.Campfire
            if q == 43:
                CurrentImage = self.WorkBench
            if q == 44:
                CurrentImage = self.WorkBenchLight
            if q == 45:
                CurrentImage = self.Furnace
            if q == 46:
                CurrentImage = self.FurnaceMarked
            if q == 50:
                 CurrentImage = self.BedDown
            if q == 51:
                 CurrentImage = self.BedUp
            if q == 52:
                 CurrentImage = self.BedDownLight
            if q == 53:
                 CurrentImage = self.BedUpLight
            if q == 60:
                 CurrentImage = self.FarmBench
            if q == 61 :
                 CurrentImage = self.FarmBenchMarked
            if q == 80 :
                 CurrentImage = self.MapBench
            if q == 81 :
                 CurrentImage = self.MapBenchMarked
            if q in self.WallImages:
                screen.blit(self.WallImages[q],(x * 64 - camera.offset.x, y * 64 - camera.offset.y))
            elif q in self.DoorImages:
                screen.blit(self.DoorImages[q],(x * 64 - camera.offset.x, y * 64 - camera.offset.y))
            elif q in self.WallImagesStone:
                screen.blit(self.WallImagesStone[q],(x * 64 - camera.offset.x, y * 64 - camera.offset.y))
            elif q in self.StoneDoorImages:
                screen.blit(self.StoneDoorImages[q],(x * 64 - camera.offset.x, y * 64 - camera.offset.y))
            else:
                screen.blit(CurrentImage,(x * 64 - camera.offset.x,y * 64 - camera.offset.y))
     
     def LoadLayer3(self, camera, screen):
           x0, y0, x1, y1 = self.VisibleRange(camera, screen)
           CurrentImage = 0 
           for y, row in enumerate(self.TileListLayer3):
             if y < y0 or y >= y1:                             
                         continue 
             for x, q in enumerate(row):
                 if x < x0 or x >= x1:                         
                                 continue 
                 if q == 0:
                     continue
                 if q == 30:
                     if self.Inside :
                         CurrentImage = self.Roof
                         CurrentImage.set_alpha(80)
                     else:
                        CurrentImage = self.Roof
                        CurrentImage.set_alpha(255)
                     screen.blit(CurrentImage,(x * 64 - camera.offset.x,y * 64 - camera.offset.y))
                 if q == 34:
                     if self.Inside :
                         CurrentImage = self.StoneRoof
                         CurrentImage.set_alpha(80)
                     else:
                         CurrentImage = self.StoneRoof
                         CurrentImage.set_alpha(255)
                     screen.blit(CurrentImage,(x * 64 - camera.offset.x,y * 64 - camera.offset.y))

     def GenerateStone(self):
              width = self.widthStoneTile
              height = self.heightStoneTile
              startingX = self.RandomStoneColumn 
              startingY = self.RandomStoneRow 
              centerX = int(width / 2)
              centerY = int(height / 2)
              ValueAsATileBeing = min(width, height) / 2
              for q in range(height):
                  for i in range(width):
                      distance = math.sqrt((i - centerX) ** 2 +(q - centerY) ** 2)
                      if distance < ValueAsATileBeing:
                            xList = startingX + i
                            yList = startingY + q
                            if 0 <= xList < self.Width and 0 <= yList < self.Height:
                                self.TileList[yList][xList] = 100

     def MineStone(self):
         for y, row in enumerate(self.TileList):
            for x, tile in enumerate(row):
                if self.TileListLayer2[y][x] == 102 :
                    self.StoneHealth[(x,y)] -= 1
                    self.HitStoneTimer = pygame.time.get_ticks()
                    self.HitStone = True
                    if self.StoneHealth[(x,y)] == 0:
                        self.TileListLayer2[y][x] = 0
                        self.AddItem("Stone" , 1)
                        del self.StoneHealth[(x,y)]

     def ReadLayer(self,player,cows,pigs):
          self.MiniMapList = [row.copy() for row in self.TileList]
          StartX = int(player.pos.x // 64)
          Xother = int((player.pos.x + player.width - 1) // 64)
          StartY = int(player.pos.y // 64)
          Yother = int((player.pos.y + player.height - 1) // 64)
          for y in range(StartY, Yother + 1):
             for x in range(StartX, Xother + 1):
                cx = int((player.pos.x + player.width / 2) // 64)
                cy = int((player.pos.y + player.height / 2) // 64)
                cx = max(0, min(self.Width - 1, cx))
                cy = max(0, min(self.Height - 1, cy))
                self.positionx = cx
                self.positiony = cy
                self.MiniMapList[cy][cx] = 1000
                for cow in cows:
                 cowX = int((cow.pos.x + cow.width / 2) // 64)
                 cowY = int((cow.pos.y + cow.height / 2) // 64)
                 cowX = max(0, min(self.Width - 1, cowX))
                 cowY = max(0, min(self.Height - 1, cowY))
                 self.MiniMapList[cowY][cowX] = 2000
                for pig in pigs:
                 pigX = int((pig.pos.x + pig.width / 2) // 64)
                 pigY = int((pig.pos.y + pig.height / 2) // 64)
                 pigX = max(0, min(self.Width - 1, pigX))
                 pigY = max(0, min(self.Height - 1, pigY))
                 self.MiniMapList[pigY][pigX] = 2001
        
          for y, row in enumerate(self.TileListLayer2):
             for x, q in enumerate(row):
                    if q != 0 and not (15 <= q <= 30):
                        self.MiniMapList[y][x] = q

          for y, i in enumerate(self.TileListLayer3):
                      for x, q in enumerate(i):
                          if q != 0:
                            self.MiniMapList[y][x] = self.TileListLayer3[y][x]
    
     def LoadMiniMap(self ,):
              CurrentTile = [0,0]
              CurrentImage = None
              for y, i in enumerate(self.MiniMapList):
                 for x, q in enumerate(i):
                     if q == 0 or q == -20 :
                         CurrentImage = self.MiniGrass1
                     if q == 1 :
                         CurrentImage = self.MiniGrass2
                     if q == 2 :
                         CurrentImage = self.MiniFlowersW
                     if q == 3 :
                         CurrentImage = self.MiniFlowersB
                     if q == 5 :
                         CurrentImage = self.MiniSeed
                     if q == 10 or q == 12:
                         CurrentImage = self.MiniTreeDown
                     if q == 11 or q == 13  :
                         CurrentImage = self.MiniTreeUP
                     if q == 14:
                         CurrentImage = self.MiniFloorWood
                     if q == 31 :
                         CurrentImage = self.MiniStoneFloor
                     if q == 34 :
                          CurrentImage = self.MiniStoneRoof   
                     if q == 100:
                         CurrentImage = self.MiniStoneTile
                     if q == 101 or q == 102:
                             CurrentImage = self.MiniStone
                     if q == -1:
                         CurrentImage = self.MiniWater
                     if q == 30:
                         CurrentImage = self.MiniRoof
                     if  q == 6 or q == 8:
                         CurrentImage = self.MiniStick
                     if  q == 7 or q == 9:
                         CurrentImage = self.MiniRock
                     if  q == 40 or q == 41:
                         CurrentImage = self.MiniChest
                     if q == 1000:
                         if self.PlayerCode == 1000:
                            CurrentImage = self.MiniPlayer
                         if self.PlayerCode == 1001:
                            CurrentImage = self.MiniPlayerGreen
                         if self.PlayerCode == 1002:
                            CurrentImage = self.MiniPlayerBlue
                         if self.PlayerCode == 1003:
                            CurrentImage = self.MiniPlayerRed
                     if q == 43 or q == 44 :
                         CurrentImage = self.MiniTable
                     if q == 42 :
                         CurrentImage = self.MiniCampFire
                     if q == 103 or q == 104:
                         CurrentImage = self.MiniIron
                     if q == 45 or q == 46:
                          CurrentImage = self.MiniFurnace
                     if q == 50 or q == 52 :
                          CurrentImage = self.MiniBedDown
                     if q == 51 or q == 53 :
                          CurrentImage = self.MiniBedUp
                     if q == 2000:
                          CurrentImage = self.MiniCow
                     if q == 2001:
                        CurrentImage  = self.MiniPig
                     self.MiniMap.blit(CurrentImage, (x * MiniTileSize[0], y * MiniTileSize[1]))
                     CurrentTile[0] += 64 
                 CurrentTile[1] += 64
                 CurrentTile[0] = 0
    
     def UpdateMinimap(self, screen, player,cows,PIGS):
        self.x = screen.get_width() - self.MiniMap.get_width() - 20
        self.y = self.MiniMap.get_height() // 9
        Timer = pygame.time.get_ticks() 
        sec = Timer/ 1000
        if sec >= self.LastTriggeredTimer:
            self.LastTriggeredTimer = sec + 0.2  
            self.MiniMap.fill((0, 0, 0, 0))
            self.ReadLayer(player,cows,PIGS)
            self.LoadMiniMap()
        screen.blit(self.MiniMap, (self.x,self.y))
        pygame.draw.rect(screen,(0, 0, 0),(self.x, self.y, self.MiniMap.get_width(), self.MiniMap.get_height()),3)      

     def ChestDisplay(self, screen, Window):
         col = 0
         row = 0
         if self.NearChest and self.ViewingChest:
            items = list(self.ChestInventoryItems.items())
            self.MaterialChestList.clear()
            ChestX = Window - self.ChestInventory.get_width()
            ChestY = self.ChestInventory.get_height() // 9
            screen.blit(self.ChestInventory, (ChestX, ChestY))
            self.YDistance  = (self.ChestInventory.get_height() -  self.ChestSlot1.get_height()*5 ) / 4
            for i in range(0,5):
                for q in range(0,5):
                    index = i * 5 + q
                    SlotX = ChestX + col * (self.ChestInventory.get_width() / 5) + 13
                    SlotY= ChestY  + i * (self.ChestSlot1.get_height() + self.YDistance)
                    slot = self.ChestSlots[index]
                    slot.fill((80, 80, 80, 0)) 
                    if index < len(items):                 
                        material, amount = items[index]
                        self.MaterialChestList[index] = material  
                        icon = self.ItemIcons.get(material)
                        if icon:
                            slot.blit(icon, (10, 10))
                        slot.blit(self.ChestFont.render(str(amount), True, (255, 255, 255)), (0, 0))
                    screen.blit(slot, (SlotX, SlotY))
                    self.ChestSlotPos[index] = (SlotX, SlotY)
                    col += 1
                row += 1
                col = 0

     def CampfireCords(self,  camera):
        Campfires = []
        for y, row in enumerate(self.TileListLayer2):
                for x, q in enumerate(row):
                   if q == 42:  # Campfire
                     screenX = x * 64 + 32 - camera.offset.x
                     screenY = y * 64 + 32 - camera.offset.y
                     Campfires.append((screenX, screenY))
        return Campfires
    
     def DrawLight(self, screen, radius, camera, darkness_amount,player,Key):
        playerX = int(player.pos.x + player.width // 2 - camera.offset.x)
        playerY = int(player.pos.y + player.height // 2 - camera.offset.y)
        darkness = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        darkness.fill((0, 0, 0, darkness_amount))
        light = pygame.Surface(screen.get_size(), pygame.SRCALPHA)
        for x, y in self.CampfireCords(camera):
            pygame.draw.circle(light,(255, 255, 255, 255),(x, y),radius)
        if Key :
            pygame.draw.circle(light,(255, 255, 255, 255),(playerX, playerY),radius)
        darkness.blit(light,(0, 0),special_flags=pygame.BLEND_RGBA_SUB)
        screen.blit(darkness, (0, 0))           

     def VisibleRange(self, camera, screen):
        x0 = max(0, int(camera.offset.x // 64))
        y0 = max(0, int(camera.offset.y // 64))
        x1 = min(self.Width,  int((camera.offset.x + screen.get_width())  // 64) + 2)
        y1 = min(self.Height, int((camera.offset.y + screen.get_height()) // 64) + 2)
        return x0, y0, x1, y1  

     def Recipie(self):
        if self.recipieId == 1:
            self.CurrentRecipie = self.Recipes["Pickaxe"]
        elif self.recipieId == 2:
            self.CurrentRecipie = self.Recipes["Axe"]
        elif self.recipieId == 3:
                    self.CurrentRecipie = self.Recipes["Tourch"]
        elif self.recipieId == 4:
                self.CurrentRecipie = self.Recipes["Clock"]
        elif self.recipieId == 5:
            self.CurrentRecipie = self.Recipes["Bucket"]
    
     def FarmRecipie(self):
             if self.recipieFarmId == 1:
                 self.CurrentRecipieFarm = self.FarmRecipes["Hoe"]
             elif self.recipieFarmId == 2:
                 self.CurrentRecipieFarm = self.FarmRecipes["PotatoSeeds"]
             elif self.recipieFarmId == 3:
                 self.CurrentRecipieFarm = self.FarmRecipes["HaySeeds"]
             elif self.recipieFarmId == 4:
                     self.CurrentRecipieFarm = self.FarmRecipes["Hoe"]
             elif self.recipieFarmId == 5:
                 self.CurrentRecipieFarm = self.FarmRecipes["Hoe"]

     def MapRecipie(self):
                  if self.recipieMapId == 1:
                      self.CurrentRecipieMap = self.MapRecipes["Papper"]
                  elif self.recipieMapId == 2:
                      self.CurrentRecipieMap = self.MapRecipes["Map"]
                  
     def IsMouseOverGui(self):
             mouse = pygame.mouse.get_pos()
             screen = pygame.display.get_surface()
             if self.NearChest and self.ViewingChest:
                 chestX = screen.get_width() - self.ChestInventory.get_width()
                 chestY = self.ChestInventory.get_height() // 9
                 chestRect = pygame.Rect(chestX, chestY,
                                     self.ChestInventory.get_width(),
                                     self.ChestInventory.get_height())
                 if chestRect.collidepoint(mouse):
                     return True
             miniRect = pygame.Rect(self.x, self.y,
                                self.MiniMap.get_width(),
                                self.MiniMap.get_height())
             if miniRect.collidepoint(mouse):
                 return True
             for rect in self.GuiRects:
                 if rect.collidepoint(mouse):
                     return True
             return False       
     
     def MineIron(self):
         for y, row in enumerate(self.TileList):
                     for x, tile in enumerate(row):
                         if self.TileListLayer2[y][x] == 104 :
                             self.StoneHealth[(x,y)] -= 1
                             self.HitStoneTimer = pygame.time.get_ticks()
                             self.HitIron = True
                             if self.StoneHealth[(x,y)] == 0:
                                 self.TileListLayer2[y][x] = 0
                                 randomIron = rng.randint(1, 3)
                                 self.AddItem("Iron" , randomIron)
                                 del self.StoneHealth[(x,y)]   
    
     def Cook(self):
        Timer = pygame.time.get_ticks()
        sec = Timer/ 1000
        if sec >= self.LastTriggeredTimer2:
            self.LastTriggeredTimer2 = sec + 0.5
            if self.HasFuel("Wood"):
                if self.HasMaterial("Iron"):
                  self.AddItemToFurnaceResult("IronIngot", 1 )
                  self.RemoveFuel("Wood")
                  self.RemoveMaterial("Iron")
                if self.HasMaterial("Meat"):
                    self.AddItemToFurnaceResult("CookedMeat", 1 )
                    self.RemoveFuel("Wood")
                    self.RemoveMaterial("Meat")
                if self.HasMaterial("Potato"):
                    self.AddItemToFurnaceResult("BackedPotato", 1 )
                    self.RemoveFuel("Wood")
                    self.RemoveMaterial("Potato")
                if self.HasMaterial("Pork"):
                    self.AddItemToFurnaceResult("CookedPork", 1 )
                    self.RemoveFuel("Wood")
                    self.RemoveMaterial("Pork")
                if self.HasMaterial("Hay" , 3):
                     self.AddItemToFurnaceResult("Bread", 1 )
                     self.RemoveFuel("Wood")
                     self.RemoveMaterial("Hay" ,3)
                     
     def SpillWater(self, player):   
          StartX = int(player.pos.x // 64)
          Xother = int((player.pos.x + player.width - 1) // 64)
          StartY = int(player.pos.y // 64)
          Yother = int((player.pos.y + player.height - 1) // 64)
          PlayerRect = pygame.Rect(player.pos.x, player.pos.y, player.width, player.height)
          for y in range(StartY, Yother + 1):
            for x in range(StartX, Xother + 1):
                self.positionx = x
                self.positiony = y
                if self.TileList[y][x] == -14:
                     pass
                if self.TileList[y][x] == -17:
                     pass
                if self.TileList[y][x] == -10 or self.TileList[y][x] == -11 :
                    self.TileList[y][x] = -11
                elif self.TileList[y][x] == -12 or self.TileList[y][x] == -13:
                    self.TileList[y][x] = -13 
                elif self.TileList[y][x] == -15 or self.TileList[y][x] == -16:
                    self.TileList[y][x] = -16 
                else:
                    self.TileList[y][x] = -1
               
     def UseHoe(self,player):
          StartX = int(player.pos.x // 64)
          Xother = int((player.pos.x + player.width - 1) // 64)
          StartY = int(player.pos.y // 64)
          Yother = int((player.pos.y + player.height - 1) // 64)
          PlayerRect = pygame.Rect(player.pos.x, player.pos.y, player.width, player.height)
          for y in range(StartY, Yother + 1):
             for x in range(StartX, Xother + 1):
                self.positionx = x
                self.positiony = y
                self.TileList[y][x] = -17
    
     def PlantPotato(self,player):
               StartX = int(player.pos.x // 64)
               Xother = int((player.pos.x + player.width - 1) // 64)
               StartY = int(player.pos.y // 64)
               Yother = int((player.pos.y + player.height - 1) // 64)
               PlayerRect = pygame.Rect(player.pos.x, player.pos.y, player.width, player.height)
               for y in range(StartY, Yother + 1):
                  for x in range(StartX, Xother + 1):
                     self.positionx = x
                     self.positiony = y
                     if self.TileList[y][x] == -10 : 
                        self.TileList[y][x] = -12 
                        self.RemoveItem("PotatoSeeds" , 1)
                     if self.TileList[y][x] == -11 : 
                        self.TileList[y][x] = -13   
                        self.RemoveItem("PotatoSeeds" , 1)
     
     def PlantHay(self,player):
                    StartX = int(player.pos.x // 64)
                    Xother = int((player.pos.x + player.width - 1) // 64)
                    StartY = int(player.pos.y // 64)
                    Yother = int((player.pos.y + player.height - 1) // 64)
                    PlayerRect = pygame.Rect(player.pos.x, player.pos.y, player.width, player.height)
                    for y in range(StartY, Yother + 1):
                       for x in range(StartX, Xother + 1):
                          self.positionx = x
                          self.positiony = y
                          if self.TileList[y][x] == -10 : 
                             self.TileList[y][x] = -15 
                             self.RemoveItem("HaySeeds" , 1)
                          if self.TileList[y][x] == -11 : 
                             self.TileList[y][x] = -16   
                             self.RemoveItem("HaySeeds" , 1)
     
     def GatherPotato(self,player):
                    StartX = int(player.pos.x // 64)
                    Xother = int((player.pos.x + player.width - 1) // 64)
                    StartY = int(player.pos.y // 64)
                    Yother = int((player.pos.y + player.height - 1) // 64)
                    PlayerRect = pygame.Rect(player.pos.x, player.pos.y, player.width, player.height)
                    for y in range(StartY, Yother + 1):
                       for x in range(StartX, Xother + 1):
                          self.positionx = x
                          self.positiony = y
                          if self.TileList[y][x] == -14 : 
                             self.TileList[y][x] = -10   
                             que  = rng.randint(1, 4)
                             self.AddItem("Potato" , que) 
                          if self.TileList[y][x] == -17 : 
                             self.TileList[y][x] = -10   
                             que  = rng.randint(1, 4)
                             self.AddItem("Hay" , que)          