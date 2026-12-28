import random
import textwrap
import pyxel
import math
import time
from enum import Enum, auto

class HealthBar:
    def __init__(self, x, y, w, h):
        self.x, self.y = x, y
        self.w, self.h = w, h
        self.current_w = w

    def update(self, player):
        self.current_w = int((self.w * player.HP)/100)

    def draw(self, player):   
        self.update(player) 
        pyxel.rect(self.x, self.y, self.current_w, self.h, 11)
        pyxel.rectb(self.x, self.y, self.w, self.h, 0)    
class DialogBox:
    def __init__(self, x, y, w, h, texts):
        self.x, self.y = x, y
        self.w, self.h = w, h
        self.texts = texts
        self.page = 0
        self.char_index = 0
        self.active = True
        self.font = pyxel.Font("4x6.bdf")
        self.max_chars = (w - 12) // 4

    def update(self):
        # permet de définir les indexes à afficher pour le texte en cours
        if not self.active:
            return

        text = self.texts[self.page]

        if self.char_index < len(text): # animation du texte qui s'affiche progressivement
            self.char_index += 1

        if pyxel.btnp(pyxel.KEY_SPACE):
            if self.char_index < len(text): # si le texte n'est pas entièrement affiché
                self.char_index = len(text) # on l'affiche entièrement
            else:
                self.page += 1 # sinon on passe à la page suivante
                self.char_index = 0  # on réinitialise l'index des caractères
                if self.page == len(self.texts):
                    self.active = False

    def draw(self):
        if not self.active:
            return

        pyxel.rect(self.x, self.y, self.w, self.h, 0)
        pyxel.rectb(self.x, self.y, self.w, self.h, 7)

        text = self.texts[self.page][:self.char_index] # utilisation de l'index d'update

        lines = textwrap.wrap(text, self.max_chars) # découpe le texte en lignes de longueur maximale max_chars

        for i, line in enumerate(lines):  # enumerate : récupère l'index et la valeur de chaque élément de la liste lines
            pyxel.text(self.x + 6, self.y + 6 + i * 8, line, 7, self.font) # affiche chaque ligne de texte dans la boîte de dialogue
        if self.char_index == len(self.texts[self.page]):  # si le texte est entièrement affiché, on affiche une flèche qui clignote pour indiquer qu'on peut passer à la page suivante
            if pyxel.frame_count % 30 < 15:
                pyxel.text(self.x + self.w - 10, self.y + self.h - 10, "↓", 10, self.font)

class Mine:
    def __init__(self, x, y):
        self.x = x 
        self.y = y
        self.etat = 1

    def draw(self, game):
        index2 = (pyxel.frame_count // 10) % 2
        a, b = game.frames[index2]
        mines_screen_y = self.y - game.camera_y
        if self.etat == 1:
            pyxel.blt(self.x, mines_screen_y, 0, 80 + a, b, 16, 16, 0)
        elif self.etat == 2:
            pyxel.blt(self.x, mines_screen_y, 0, 112,0, 16, 16, 0)
        elif self.etat == 3:
            pyxel.blt(self.x, mines_screen_y, 0, 128,0, 16, 16, 0)

class Fish: 
    def __init__(self, x, y):
        self.spawn_x = x
        self.spawn_y = y
        self.x = x
        self.y = y
        self.speed = 2
        self.etat = 1
        self.sens = 1
        self.rayon = 50
        self.temps_sortie = time.time()

    def draw(self, camera_y):
        screen_y = self.y - camera_y
        if self.etat == 1:
            pyxel.blt(self.x, screen_y, 0, 144, 0, self.sens*16, 16, 0)
        else:
            pyxel.blt(self.x, screen_y, 0, 160, 0, self.sens*16, 16, 0)

class Player: 
    def __init__(self, x, y):
        self.x = x 
        self.y = y
        self.speed = 2
        self.sens = 1
        self.HP = 100
    
    def draw(self, game):
        
        index = (pyxel.frame_count // 4) % 5
        u, v = game.frames[index]
        player_screen_y = self.y - game.camera_y
        pyxel.blt(self.x,player_screen_y, 0, u, v, self.sens*16, 22, 0)

class GameState(Enum):
    MENU = auto()
    DIALOG = auto()
    PLAYING = auto()
    DEAD = auto()

class Game:
    def __init__(self):
        pyxel.init(256, 256)
        self.state = GameState.MENU
        self.camera_y = 0
        self.frames = [(i * 16, 0) for i in range(7)] #tuples pour affichage d'animation 16x16
        pyxel.load("res.pyxres")
        self.player = Player(128, 128)
        self.mines = [Mine(random.randint(0, 250), random.randint(0, 1778))  for i in range(60)]
        self.fishes = [Fish(50, 50), Fish(200, 100), Fish(550, 150)]
        self.dialogue = DialogBox(10, 190, 236, 56, [
            """*pleure*""",
            """...""",
            """AAAAAAAAHHH !!!""",
            """T-tu m'as fait p-peur!""",
            """Qui es-tu et qu'est-ce que tu fais ici ?""",
            """...""",
            """Eh bien... """,
            """Mon frère est allé faire de la plongé ici, et il n'est pas remonté depuis. """,
            """Je m'inquiète beaucoup et l'océan... c'est pas mon fort...""",
            """La zone est connue pour être dangereuse et pleine de chemins sinueux...""",
            """J-j'aimerais tellement aller le chercher mais j'ai peur, je n'y arriverais pas. J'ai raté à mon role de grande soeur bouhouuu...""",
            """*pleure*""",
            """....""",
            """C'est vrai?? Tu voudrais bien ???""",
            """...""",
            """C'est formidable merci beaucoup!! Je vais t'expliquer le principe : ..."""
])
        self.health_bar = HealthBar(10, 10, 75, 4)
        pyxel.run(self.update, self.draw)

    def update_menu(self):
        if self.state == GameState.MENU and pyxel.btnp(pyxel.KEY_RETURN):
            self.state = GameState.DIALOG

    def update_player(self):
        if pyxel.btn(pyxel.KEY_RIGHT) or pyxel.btn(pyxel.KEY_D):
            self.player.x += self.player.speed
            self.player.sens = 1
        if pyxel.btn(pyxel.KEY_LEFT) or pyxel.btn(pyxel.KEY_Q):
            self.player.x -= self.player.speed
            self.player.sens = -1
        if pyxel.btn(pyxel.KEY_DOWN) or pyxel.btn(pyxel.KEY_S):
            self.player.y += self.player.speed
        if pyxel.btn(pyxel.KEY_UP) or pyxel.btn(pyxel.KEY_Z):
            self.player.y -= self.player.speed
        if pyxel.btnp(pyxel.KEY_ESCAPE):
            pyxel.quit()
    
        # CAMERA
        position_camera = self.player.y + 11 - 128
        self.camera_y = max(0, min(1544, position_camera))
        self.player.x = max(0, min(240, self.player.x))
        self.player.y = max(0, min(1778, self.player.y))

        if self.player.HP <= 0:
            self.state = GameState.DEAD
    
    def bounce_back(self, player, obj, distance=15):
        if obj.x < player.x:
            player.x += distance
        elif player.x < obj.x:
            player.x -= distance
        if obj.y < player.y:
            player.y += distance
        elif player.y < obj.y:
            player.y -= distance

    def detect_collision(self, player, obj):
        return obj.x -8 < player.x < obj.x + 8 and obj.y -8 < player.y < obj.y + 8
       
    def update_collisions(self):
        # MINES
        for mine in self.mines:
            if self.detect_collision(self.player, mine):
                self.player.HP -= 5
                self.bounce_back(self.player, mine)
                mine.etat=2

        # FISH
        for fish in self.fishes:
            if self.detect_collision(self.player, fish):
                self.player.HP -= 5
                self.bounce_back(self.player, fish)
                fish.etat = 0
        
    def update_fishes(self):
        for fish in self.fishes:
            dist = math.dist((self.player.x, self.player.y), (fish.x, fish.y))
            dist_retour = math.dist((fish.x, fish.y),(fish.spawn_x, fish.spawn_y))
            
            if dist < fish.rayon:
                fish.etat = 2
                fish.temps_sortie = None   #effacer le chrono
            else:
                if fish.temps_sortie is None:
                    fish.temps_sortie = time.time()
                elif time.time() - fish.temps_sortie >= 2:
                    fish.etat = 1
                
            if fish.etat == 2 and dist >0:
                fish.x += (self.player.x - fish.x)/ dist 
                fish.y += (self.player.y - fish.y) / dist
                if fish.x < self.player.x:
                    fish.sens = -1
                else:
                    fish.sens = 1
            
            if fish.etat == 1 and dist_retour > 1 :
                fish.x += (fish.spawn_x - fish.x) / dist_retour
                fish.y += (fish.spawn_y - fish.y) / dist_retour
                if fish.spawn_x > fish.x:
                    fish.sens = -1
                else:
                    fish.sens = 1
    
    def update_mines(self):
        mines_to_remove =[]
        for mine in self.mines:
            if mine.etat == 2 or mine.etat == 3:
                mine.etat += 1
            elif mine.etat == 4:
                mines_to_remove.append(mine)
        for mine in mines_to_remove:
            self.mines.remove(mine)
        
    def update(self):
        if self.state == GameState.MENU:
            self.update_menu()
        elif self.state == GameState.DIALOG:
            self.dialogue.update()
            if not self.dialogue.active:
                self.state = GameState.PLAYING
        elif self.state == GameState.PLAYING:
            self.update_player()
            self.update_collisions()
            self.update_fishes()
            self.update_mines()

    def draw(self):
        if self.state == GameState.MENU:
            pyxel.cls(3)
            pyxel.text(120, 100, "MENU", 11)
            pyxel.text(90, 120, "Press Enter to start", 7)

        elif self.state == GameState.DIALOG:
            pyxel.cls(3)
            pyxel.blt(50,50,0, 14, 24, 68, 140, 7)
            self.dialogue.draw()
            
        elif self.state == GameState.PLAYING:
            pyxel.cls(3)
            pyxel.bltm(0, 0, 0,0, self.camera_y, 256, 256)
            
            # JOUEUR
            self.player.draw(self)

            # MINES
            for mine in self.mines:
                mine.draw(self)

            #ENNEMI
            for fish in self.fishes:
                fish.draw(self.camera_y)

            # BARRE DE VIE
            self.health_bar.draw(self.player)

        elif self.state == GameState.DEAD:
            pyxel.cls(0)
            pyxel.text(110, 100, "GAME OVER", 8)
        
if __name__ == "__main__":
    Game()
