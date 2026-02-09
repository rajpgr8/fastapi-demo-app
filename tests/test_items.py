from fastapi import status


def test_create_item(client):
    response = client.post(
        "/api/v1/items/",
        json={"title": "Test Item", "description": "This is a test item"},
    )
    assert response.status_code == status.HTTP_201_CREATED
    data = response.json()
    assert data["title"] == "Test Item"
    assert data["description"] == "This is a test item"
    assert "id" in data


def test_read_items(client):
    response = client.get("/api/v1/items/")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_read_item(client):
    # First create an item
    create_response = client.post(
        "/api/v1/items/",
        json={"title": "Item to Read", "description": "Reading this item"},
    )
    item_id = create_response.json()["id"]

    response = client.get(f"/api/v1/items/{item_id}")
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["title"] == "Item to Read"
    assert data["id"] == item_id


def test_update_item(client):
    # First create an item
    create_response = client.post(
        "/api/v1/items/",
        json={"title": "Item to Update", "description": "Updating this item"},
    )
    item_id = create_response.json()["id"]

    response = client.put(
        f"/api/v1/items/{item_id}",
        json={"title": "Updated Item", "description": "Updated description"},
    )
    assert response.status_code == status.HTTP_200_OK
    data = response.json()
    assert data["title"] == "Updated Item"
    assert data["description"] == "Updated description"


def test_delete_item(client):
    # First create an item
    create_response = client.post(
        "/api/v1/items/",
        json={"title": "Item to Delete", "description": "Deleting this item"},
    )
    item_id = create_response.json()["id"]

    response = client.delete(f"/api/v1/items/{item_id}")
    assert response.status_code == status.HTTP_204_NO_CONTENT

    # Verify it's gone
    get_response = client.get(f"/api/v1/items/{item_id}")
    assert get_response.status_code == status.HTTP_404_NOT_FOUND
