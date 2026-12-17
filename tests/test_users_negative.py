def test_get_nonexistent_user_returns_404(users_api):
    response = users_api.get_user(999)

    assert response.status_code == 404
    
def test_create_user_without_email(users_api, user_payloads):
    user_data = user_payloads["invalid_user"]

    response = users_api.create_user(user_data)

    assert response.status_code == 201
    assert "email" not in response.json()