import pyxel

class C4:
    def __init__(self):
        self.degat = 50
        self.range = 20
        self.KB = 5

        # Definie lors du lancer
        self.pos_x = None
        self.pos_y = None

    def lancer(self, pp_x, pp_y):
        pyxel.sound(0)
        self.pos_x = pp_x
        self.pos_y = pp_y
    
    def boom(self):
        
        

class grenade:
    def __init__(self, degat, range, KB, biptime):
        self.degat = degat
        self.range = range
        self.KB = KB
        self.biptime = biptime

        self.pos_x = None
        self.pos_y = None

    def lancer(self, pp_x, pp_y):
        pyxel.sound(0)
        self.pos_x = pp_x
        self.pos_y = pp_y