import json
import pytest
import requests


# https://jsonplaceholder.typicode.com/guide/

def test_jsonplaceholder_posts():
    r = requests.get('https://jsonplaceholder.typicode.com/posts')
    assert r.status_code == 200
    data = r.json()
    assert len(data) == 100
    x = data[0]
    assert x['id'] == 1
    assert 'title' in x
    assert 'body' in x
    assert x['userId'] == 1


@pytest.mark.parametrize("id1,status", [
    (1, 200),
    (2, 200),
    (101, 404)
])
def test_jsonplaceholder_post(id1, status):
    r = requests.get(f'https://jsonplaceholder.typicode.com/posts/{id1}')
    assert r.status_code == status
    if status == 200:
        data = r.json()
        assert data['id'] == id1
        assert 'title' in data
        assert 'body' in data
        assert data['userId'] == 1


@pytest.mark.parametrize('id,title,body,userId', [
    (101, 'title1', 'body1', 1),
    (101, 'title2', 'body2', 1),
    (101, 'title3', 'body3', 1),
])
def test_jsonplaceholder_create(id, title, body, userId):
    r = requests.post('https://jsonplaceholder.typicode.com/posts',
                      data=json.dumps({'title': title, 'body': body, 'userId': userId}),
                      headers={'Content-type': 'application/json; charset=UTF-8'})
    assert r.status_code == 201
    data = r.json()
    assert data['id'] == id
    assert data['title'] == title
    assert data['body'] == body
    assert data['userId'] == userId


@pytest.mark.parametrize('id,title,body,userId', [
    (1, 'title1', 'body1', 1),
    (2, 'title2', 'body2', 1),
    (3, 'title3', 'body3', 1),
])
def test_jsonplaceholder_update(id, title, body, userId):
    r = requests.put(f'https://jsonplaceholder.typicode.com/posts/{id}',
                     data=json.dumps({'id': id, 'title': title, 'body': body, 'userId': userId}),
                     headers={'Content-type': 'application/json; charset=UTF-8'})
    assert r.status_code == 200
    data = r.json()
    assert data['id'] == id
    assert data['title'] == title
    assert data['body'] == body
    assert data['userId'] == userId


@pytest.mark.parametrize('n', [1, 2, 3])
def test_jsonplaceholder_delete(n):
    r = requests.delete(f'https://jsonplaceholder.typicode.com/posts/{n}')
    assert r.status_code == 200
