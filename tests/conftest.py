import pytest
from fastapi.testclient import TestClient

from app.main import app, store


@pytest.fixture
def client():
    # 每個測試開始前都清空資料，測試之間才不會互相影響
    with TestClient(app) as c:
        store.reset()
        yield c
