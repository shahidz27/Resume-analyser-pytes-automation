import pytest
import requests

from config import *


def test_valid_registration(unique_user):

    response = requests.post(
        f"{BASE_URL}{REGISTER_ENDPOINT}",
        json=unique_user
    )

    assert response.status_code == 201

    body = response.json()

    assert "token" in body
    assert "user" in body


@pytest.mark.parametrize(
    "payload",
    [
        {
            "password": "Password@123"
        },
        {
            "email": "test@gmail.com"
        },
        {}
    ]
)
def test_invalid_registration(payload):

    response = requests.post(
        f"{BASE_URL}{REGISTER_ENDPOINT}",
        json=payload
    )

    assert response.status_code in [400, 422]