import json

with open("C:\\Users\\nishapa@amdocs.com\\OneDrive - AMDOCS\\Desktop\\file.json") as f:
    data = json.load(f)             #############load is converting json to dictionary  ###method    used to load the external json file
    print(data)
    print(data['courses'][1]['title'])   #should print title as "API Python"

    print(data['courses'][2]['details']['site'])
    print(data['dashboard']['website'])

    print(type(data['courses']))


    for course in data['courses']:
        print(course)
        if course['title'] == "API Java":
            print(course['price'])



with open("C:\\Users\\nishapa@amdocs.com\\OneDrive - AMDOCS\\Desktop\\file1.json") as fi:
    data2 = json.load(fi)
    print(data == data2)
    assert data == data2        #####Using assert it's saying test pass or fail and will compare as well


print(data['courses'][2]['copies'])