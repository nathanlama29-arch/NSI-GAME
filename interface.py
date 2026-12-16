import pyxel

class Jeu:
    def __init__(self):
        self.interface = Interface()
        
        pyxel.init(256, 256)
        pyxel.run(self.u, self.d)
        

    def u(self):
        pass
    
    def d(self):
        self.interface.main_UI_draw()

class Interface:
    def __init__(self):
        self.hard_mode = False
        self.game_launch = False
        
        self.cursor_x = 128
        self.cursor_y = 128
        
        
        self.char_index = 0
    
    def main_UI_draw(self):
        pyxel.cls(0)
       
        pyxel.rect(14, 14, 228, 228, 5)
        pyxel.rect(18, 18, 220, 220, 12)
        pyxel.text(40, 25, 'SAVIOR OF ABYSSAL', 0)
        
        pyxel.rect(25, 190, 60, 26, 11)
        pyxel.text(45, 200, 'Easy', 0)
        
        pyxel.rect(92, 190, 60, 26, 1)
        pyxel.text(113, 200, 'Start', 0)
        
        pyxel.rect(159, 190, 60, 26, 14)
        pyxel.text(179, 200, 'Hard', 0)
        
        self.display_character()
        self.updating_cursor()
        
    def updating_cursor(self):
        self.cursor_x = pyxel.mouse_x
        self.cursor_y = pyxel.mouse_y
        pyxel.circb(self.cursor_x,self.cursor_y,4, 8)
    
    def interaction_handler(self):
        x = self.cursor_x
        y = self.cursor_y
        
        if  103 <= y <= 103+15:
            if 10 <= x <= 10+30:
                self.hard_mode = False
            elif 50 <= x <= 50+30:
                self.game_launch = True
            elif 88 <= x <= 88+30:
                self.hard_mode = True
    
    def display_character(self):
        pyxel.load("interface.pyxres")
        pyxel.image(0)
        pyxel.blt(25, 125, 0, 0, 0, 16, 16, 12, 0, 3)
        pyxel.blt(92, 125, 0, 16, 0, 16, 16, 12, 0, 3)
        pyxel.blt(159, 125, 0, 32, 0, 16, 16, 12, 0, 3)
                
                
Jeu()
