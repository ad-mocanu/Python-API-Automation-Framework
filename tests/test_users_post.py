def test_create_user_returns_201(users_api, user_payloads):
    user_data = user_payloads["valid_user"]

    response = users_api.create_user(user_data)

    assert response.status_code == 201
    
def test_create_user_returns_correct_data(users_api, user_payloads):
    user_data = user_payloads["valid_user"]

    response = users_api.create_user(user_data)
    response_data = response.json()

    assert response_data["name"] == user_data["name"]
    assert response_data["username"] == user_data["username"]
    assert response_data["email"] == user_data["email"]
    assert "id" in response_data