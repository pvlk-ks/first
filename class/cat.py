class pet:
    
    def __init__(self, name = '', fullness = 50, happiness = 50):
        self.name = name
        self.fullness = fullness
        self.happiness = happiness
        
    def eating(self, food):
        self.fullness += food
        
    def playing(self, play):
        self.happiness += play
        self.fullness -= play//2
        
    def __str__(self):
        return(f'name: {self.name} | fullness: {self.fullness} | happiness: {self.happiness}')
    
cat = pet('bars')
cat.playing(40)
cat.eating(60)
print(cat)