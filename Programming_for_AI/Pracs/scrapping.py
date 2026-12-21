import requests

response = requests.get('https://horizon.ucp.edu.pk')

print(response.content)