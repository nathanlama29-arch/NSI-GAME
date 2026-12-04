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
        pass
    
    def main_UI_draw(self):
        pyxel.rect(16, 16, 224, 224, 14)

