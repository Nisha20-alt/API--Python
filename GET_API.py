import json

import requests

response = requests.get('http://rahulshettyacademy.com/Library/GetBook.php',params={'AuthorName':'Rahul Shetty Academy'})
print(response.text)
# print(type(response.text))
#
# dict_response = json.loads(response.text)
# print(type(dict_response))
# print(dict_response[1]['isbn'])


####Or u can use below method also instead of above one
json_response = response.json()
print(type(json_response))
print(json_response[1]['isbn'])
print(response.status_code)
assert response.status_code == 200
res_headers = response.headers
print(res_headers)
assert res_headers['Content-Type'] == 'application/json;charset=UTF-8'
print(response.cookies)

### print result with isbn=RS568
for book in json_response:
    if book['isbn'] == 'RS568':
        print(book)
        break    ##if u will not use break then loop will continue to itrate the values, so u r assert will fail assert book == expectedBook

expectedBook = {'book_name': 'Postman Automation using JS', 'isbn': 'RS568', 'aisle': '128'}
print(expectedBook)
assert book == expectedBook