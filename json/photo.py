from pathlib import Path
import yaml
import json
import datetime

with open('settings.yaml', 'w') as file:
    yaml.dump({'location' : 'location', 'copy' : 'copy'}, file)
    
with open('settings.yaml', 'r') as file:
    file = yaml.load(file, Loader=yaml.FullLoader)
    
    copy = file['copy']
    location = file['location']
    
    data = Path(__file__)
    path_location = Path(location)
    path_copy = Path(copy)
    if path_copy.exists():
        
        with open(path_location / 'cat.png', 'rb') as photo:
            photo = photo.read()
            
        with open(path_copy / 'cat.png', 'wb') as cat:
            cat = cat.write(photo)
            
        with open('status.json', 'w') as file:
            json.dump({'status' : 'successful', 'time' : str(datetime.datetime.now())}, file, indent=2)
            
        with open('status.json', 'r') as file:
            print(json.load(file))
            
    else:
        path_copy.mkdir()
