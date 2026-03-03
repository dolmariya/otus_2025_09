import pytest
import requests


# https://www.openbrewerydb.org

@pytest.mark.parametrize('id,name', [
    ('b54b16e1-ac3b-4bff-a11f-f7ae9ddc27e0', 'MadTree Brewing 2.0'),
    ('5128df48-79fc-4f0f-8b52-d06be54d0cec', '(405) Brewing Co'),
    ('34e8c68b-6146-453f-a4b9-1f6cd99a5ada', '1 of Us Brewing Company'),
])
def test_opendrewerydb_get(id, name):
    r = requests.get(f'https://api.openbrewerydb.org/v1/breweries/{id}')
    assert r.status_code == 200
    data = r.json()
    assert data['id'] == id
    assert data['name'] == name

@pytest.mark.parametrize('n', [3,5,7])
def test_opendrewerydb_list(n):
    r = requests.get('https://api.openbrewerydb.org/v1/breweries', params={'per_page': n})
    assert r.status_code == 200
    data = r.json()
    assert len(data) == n

def test_opendrewerydb_random():
    r = requests.get('https://api.openbrewerydb.org/v1/breweries/random')
    assert r.status_code == 200
    data = r.json()
    assert 'id' in data[0]
    assert 'name' in data[0]

@pytest.mark.parametrize('query,id', [
    ('texas', '00950932-b737-4232-a18b-84106a891c93'),
    ('florida', '028c442f-1eaa-45b0-b4be-3871ed49f217'),
    ('moskow', '31faee5a-2a58-4708-9c78-7cda5832207c'),
])
def test_opendrewerydb_search(query, id):
    r = requests.get('https://api.openbrewerydb.org/v1/breweries/search', params={'query': query, 'per_page': 1})
    assert r.status_code == 200
    data = r.json()
    assert data[0]['id'] == id

def test_opendrewerydb_meta():
    r = requests.get('https://api.openbrewerydb.org/v1/breweries/meta')
    assert r.status_code == 200
    data = r.json()
    assert 'total' in data