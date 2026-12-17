import pytest

from api.users_api import UsersAPI
from utils.data_loader import load_test_data


@pytest.fixture
def users_api():
    return UsersAPI()


@pytest.fixture
def user_payloads():
    return load_test_data("users.json")