import pytest
import requests

from config import *


def test_valid_login():

    payload = {
        "email": "shahidalloor@gmail.com",
        "password": "123456"
    }

    response = requests.post(
        f"{BASE_URL}{LOGIN_ENDPOINT}",
        json=payload
    )

    assert response.status_code == 200
    assert "token" in response.json()


@pytest.mark.parametrize(
    "payload",
    [
        {
            "email": "invalid@gmail.com",
            "password": "123456"
        },
        {
            "email": "shahidalloor@gmail.com",
            "password": "wrongpassword"
        },
        {}
    ]
)
def test_invalid_login(payload):

    response = requests.post(
        f"{BASE_URL}{LOGIN_ENDPOINT}",
        json=payload
    )

    assert response.status_code in [400, 401, 422]