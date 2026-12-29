import requests,json


response= requests.get("https://api.stackexchange.com/2.3/questions?order=desc&sort=activity&site=stackoverflow")

print(response.status_code)
print(response.json())

for question in response.json()['items']:
    print("Question Title:", question['title'])
    print("Question Link:", question['link'])
    print("\n")