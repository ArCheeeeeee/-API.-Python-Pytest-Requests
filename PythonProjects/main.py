import requests

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '2d3bb8829a559dace8d0496fbb8cb9c1'
HEADER = {'Content-Type' : 'application/json', 
           'trainer_token': TOKEN}
body_registration = {
    "trainer_token": TOKEN,
    "email": "archeechee@yandex.ru",
    "password": "008711qQ118700",
    "password_re": "008711qQ118700"
}

body_confirmation = {
    "trainer_token": TOKEN
    
}
body_create = {
    "name": "Бульбазавр",
    "photo_id": 12
}
body_change = {
    "pokemon_id": "335144",
    "name": "New Name",
    "photo_id": 2
}
body_add = {
    "pokemon_id": "335144"
}

'''response = requests.post (url = f'{URL}/trainers/reg', headers = HEADER, json = body_registration)
print(response.text)'''

'''response_confirmation = requests.post (url= f'{URL}/trainers/confirm_email', headers = HEADER, json = body_confirmation)
print(response_confirmation.text)'''

'''response_create = requests.post (url= f'{URL}/pokemons', headers = HEADER, json = body_create)
print(response_create.text)'''

'''response_change = requests.put (url= f'{URL}/pokemons', headers = HEADER, json = body_change)
print(response_change.text)'''

response_add = requests.post (url = f'{URL}/trainers/add_pokeball', headers = HEADER, json = body_add)
print(response_add.text)