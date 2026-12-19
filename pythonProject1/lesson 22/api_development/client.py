import requests

api_url ="http://127.0.0.1:8000/create_person"

person_data = {"name":"Erona","age":26}

response = requests.post(api_url,json=person_data)

print("Response",response.json())
print("response Code", response.status_code)