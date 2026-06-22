import uuid
import pytest
import requests

from config import *


@pytest.fixture
def unique_user():

    return {
        "email": f"qa_{uuid.uuid4().hex[:8]}@gmail.com",
        "password": "Password@123"
    }


@pytest.fixture
def auth_token(unique_user):

    response = requests.post(
        f"{BASE_URL}{REGISTER_ENDPOINT}",
        json=unique_user
    )

    return response.json()["token"]


@pytest.fixture
def auth_headers(auth_token):

    return {
        "Authorization": f"Bearer {auth_token}"
    }


@pytest.fixture
def job_description():

    return {
        "jobDescription": "Software Engineer"
    }