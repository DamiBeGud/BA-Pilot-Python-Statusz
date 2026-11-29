import pytest
from fastapi.testclient import TestClient

from parcel_packing.app import app


client = TestClient(app)


def test_statusz_is_reachable():
    response = client.get("/statusz")

    assert response.status_code == 200
    assert response.json() == {"status": "ready"}


@pytest.mark.parametrize(
    ("items", "expected"),
    [
        (0, {"full_boxes": 0, "remainder": 0, "total_boxes": 0}),
        (12, {"full_boxes": 2, "remainder": 0, "total_boxes": 2}),
        (17, {"full_boxes": 2, "remainder": 5, "total_boxes": 3}),
    ],
)
def test_packing_counts(items, expected):
    response = client.post("/pack", json={"items": items, "box_capacity": 6})

    assert response.status_code == 200
    assert response.json() == expected


@pytest.mark.parametrize(
    "body",
    [
        {"items": 17, "box_capacity": 0},
        {"items": 1001, "box_capacity": 6},
        {"items": "17", "box_capacity": 6},
        {"items": 17, "box_capacity": 6, "unknown": True},
    ],
)
def test_rejects_invalid_packing_request(body):
    assert client.post("/pack", json=body).status_code == 422
