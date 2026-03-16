import requests
from Payload import*
from Utilities.resources import *
from Utilities.configuration import *

addurl= getconfig()['API']['endpoint'] + APIResource.addresource
headers={"Content-Type": "application/json"}

response = requests.post(addurl,json=addBook("SYRC"),headers=headers)

print(response.json())
json = response.json()
#print(json)
bookID = json['ID']
print(bookID)

#########Delete API########
deltAPI = getconfig()['API']['endpoint'] + APIResource.deleteresource

Delt_API = requests.post(deltAPI,json={"ID": bookID},headers=headers)

Delt_json = Delt_API.json()
print(Delt_json)