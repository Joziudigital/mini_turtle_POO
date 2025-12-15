class Tortuga:
    def __init__(self):
        self.position_x = 0
        self.position_y = 0
        
    def adelante(self, pasos):
        print(" "*self.position_x + "-"*pasos+"m>")
        self.position_x += pasos
        return self
    
    def abajo(self, pasos):
        for _ in range(pasos):
            print(" "*self.position_x + "|")
        print(" "*self.position_x + "v")
            self.position_y += 1
        return self
    
    def reiniciar(self):
        self.position_x = 0
        self.position_y = 0
        return self