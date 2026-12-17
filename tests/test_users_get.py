from api.users_api import UsersAPI
from utils.assertions import assert_status_code, assert_response_contains_keys

def test_get_users_returns_200(users_api: UsersAPI):
    response = users_api.get_users()

    assert_status_code(response, 200)

    user_data = response.json()[0]

    assert_response_contains_keys(
        user_data,
        ["id", "name", "username", "email"]
    )
    

def test_get_users_returns_list(users_api: UsersAPI):
    response = users_api.get_users()

    assert isinstance(response.json(), list)
    
