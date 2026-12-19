def test_create_wish(client):
    res = client.post("/wishes", json={"title": "深色模式"})
    assert res.status_code == 201
    assert res.json()["title"] == "深色模式"
    assert res.json()["votes"] == 0


def test_title_is_required(client):
    res = client.post("/wishes", json={"title": ""})
    assert res.status_code == 422


def test_vote(client):
    wish_id = client.post("/wishes", json={"title": "匯出 Excel"}).json()["id"]
    client.post(f"/wishes/{wish_id}/vote")
    res = client.post(f"/wishes/{wish_id}/vote")
    assert res.json()["votes"] == 2


def test_vote_unknown_wish_returns_404(client):
    res = client.post("/wishes/999/vote")
    assert res.status_code == 404


def test_wishes_sorted_by_votes(client):
    """規格：票數多的排前面；票數一樣時，先許願的排前面。"""
    client.post("/wishes", json={"title": "A"})
    b = client.post("/wishes", json={"title": "B"}).json()["id"]
    client.post("/wishes", json={"title": "C"})
    client.post(f"/wishes/{b}/vote")  # B 有 1 票，A 和 C 都是 0 票

    titles = [w["title"] for w in client.get("/wishes").json()]
    assert titles == ["B", "A", "C"]


def test_priority_defaults_to_3_and_must_be_1_to_5(client):
    assert client.post("/wishes", json={"title": "A"}).json()["priority"] == 3
    assert client.post("/wishes", json={"title": "A", "priority": 9}).status_code == 422
