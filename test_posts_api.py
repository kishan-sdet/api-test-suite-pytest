import pytest
import requests

BASE = "https://jsonplaceholder.typicode.com"


@pytest.fixture(scope="session")
def api():
    s = requests.Session()
    s.headers.update({"Accept": "application/json"})
    return s


def test_get_all_posts(api):
    r = api.get(f"{BASE}/posts", timeout=10)
    assert r.status_code == 200
    assert len(r.json()) == 100


@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_post_by_id(api, post_id):
    r = api.get(f"{BASE}/posts/{post_id}", timeout=10)
    assert r.status_code == 200
    body = r.json()
    assert body["id"] == post_id
    assert {"userId", "title", "body"} <= body.keys()


def test_post_not_found(api):
    assert api.get(f"{BASE}/posts/9999", timeout=10).status_code == 404


def test_create_post(api):
    payload = {"title": "t", "body": "b", "userId": 1}
    r = api.post(f"{BASE}/posts", json=payload, timeout=10)
    assert r.status_code == 201
    assert r.json()["title"] == "t"


def test_filter_by_user(api):
    r = api.get(f"{BASE}/posts", params={"userId": 1}, timeout=10)
    assert r.status_code == 200
    assert all(p["userId"] == 1 for p in r.json())
