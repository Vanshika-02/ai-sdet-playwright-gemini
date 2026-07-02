import requests


def test_get_users():
    response = requests.get(
        "https://jsonplaceholder.typicode.com/users"
    )

    assert response.status_code == 200

    data = response.json()

    assert len(data) > 0

    assert "name" in data[0]

    assert "email" in data[0]