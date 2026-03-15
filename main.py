import json
data = '{"name" : "Nisha", "lang" : ["Python", "Java"]}'

print(type(data))
print(data)
dict_file = json.loads(data)
print(dict_file)
print(type(dict_file))

print(dict_file['name'])

list_file = dict_file['lang']
print(type(list_file))
print(list_file[0])

#or also use below method in one file
print(dict_file['lang'][0])

