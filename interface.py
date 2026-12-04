import pyxel

class Jeu:
    def __init__(self):
        pyxel.init(256, 256)
        pyxel.run(self.u, self.d)

        self.interface = Interface()

    def u(self):
        pass
    
    def d(self):
        self.interface.main_UI_draw()

class Interface:
    def __init__(self):
        self.cursor_x = 128
        self.cursor_y = 128
    
    def main_UI_draw(self):
        pyxel.rect(18, 18, 224, 224, 5)
        pyxel.rect(14, 14, 224, 224, 12)
        pyxel.text(40, 25, 'Lobby - TEST')
        
        pyxel.rect(10, 103, 30, 15, 11)
        pyxel.text(15, 103, 'Easy', 0)
        
        pyxel.rect(50, 103, 30, 15, 1)
        pyxel.text(55, 103, 'Start', 0)
        
        pyxel.rect(88, 103, 30, 15, 14)
        pyxel.text(93, 103, 'Hard', 0)
        
    def UInteraction_handler(self):
        self.cursor_x = pyxel.mouse_x()
        self.cursor_y = pyxel.mouse_y()
    
    def updating_menu(self):
        x = self.cursor_x
        y = self.cursor_y
        
        if  103 <= y <= 103+15:
            if 10 <= x <= 10+30:
                #Easy Mode
            elif 50 <= x <= 50+30:
                #Launch
            elif 88 <= x <= 88+30:
                #Hard Mode
