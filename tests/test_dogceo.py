import json
import pytest
import requests
import logging


# https://dog.ceo/dog-api/

def test_dog_list_all():
    r = requests.get('https://dog.ceo/api/breeds/list/all')
    assert r.status_code == 200
    data = r.json()
    assert data['status'] == 'success'
    assert 'message' in data

def test_dog_random():
    r = requests.get('https://dog.ceo/api/breeds/image/random')
    assert r.status_code == 200
    data = r.json()
    assert data['status'] == 'success'

@pytest.mark.parametrize('n', [1,2,3])
def test_dog_random_n(n):
    r = requests.get(f'https://dog.ceo/api/breeds/image/random/{n}')
    assert r.status_code == 200
    data = r.json()
    assert data['status'] == 'success'
    assert len(data['message']) == n

@pytest.mark.parametrize('breed', ['hound','african','dalmatian'])
def test_dog_breed_random(breed):
    r = requests.get(f'https://dog.ceo/api/breed/{breed}/images/random')
    assert r.status_code == 200
    data = r.json()
    assert data['status'] == 'success'

@pytest.mark.parametrize('breed,message', [
    ('hound', '["afghan", "basset", "blood", "english", "ibizan", "plott", "walker"]'),
    ('wolfhound', '["irish"]'),
    ('deerhound', '["scottish"]')
])
def test_dog_sub_list(breed, message):
    r = requests.get(f'https://dog.ceo/api/breed/{breed}/list')
    assert r.status_code == 200
    data = r.json()
    assert data['status'] == 'success'
    assert json.dumps(data['message'], sort_keys=True) == message
