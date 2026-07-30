class song:
    
    def __init__(self, title, artist):
        self.title = title.capitalize()
        self.artist = artist.capitalize()
        
    def __str__(self):
        return f'{self.title} --- {self.artist}'
    
    
class playlist:
    
    songs = []
    
    def add(self, song):
        self.songs.append(song)
        return self.songs
    
    def __len__(self):
        return len(self.songs)
    
    def show(self):
        return '\n'.join(i for i in self.songs)
        
        
    
    
    
    
song1 = song('red', 'artic Monkeys')
song2 = song('killer Queen', 'queen')

play = playlist()

print (f'Now playing: {song1} \nThe Next track: {song2}')
print(play.add('kbgf'))
print(play.add('gggg'))
print(len(play))
print(play.show())