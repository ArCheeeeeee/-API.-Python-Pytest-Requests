import requests
import pytest

URL = 'https://api.pokemonbattle.ru/v2'
TOKEN = '2d3bb8829a559dace8d0496fbb8cb9c1'
HEADER = {'Content-Type' : 'application/json', 
           'trainer_token': TOKEN}
TRAINER_ID = '38188'

def test_status_code():
    response = requests.get(url = f'{URL}/trainers', params = {'trainer_id' : TRAINER_ID})
    assert response.status_code == 200