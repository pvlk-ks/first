# import json
import yaml


data = {
    'id': 525,
    'name': 'ks',
    'price': ['a', 's', 'f'],
    'inStoke': False
}

# # json_data = json.dumps(data)
# # dict_data = json.loads(json_data)
# # print(json_data)
# # print(dict_data)

# with open('data.json', 'w') as file:
#     json.dump(data, file, indent=2)
# with open('data.json', 'r') as file:
#     print(json.load(file ))

with open('data.yaml', 'w') as file:
    yaml.dump(data, file)
with open('data.yaml', 'r') as file:
    print(yaml.load(file, Loader=yaml.FullLoader))