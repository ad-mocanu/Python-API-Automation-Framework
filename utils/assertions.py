def assert_status_code(response, expected_status_code):
    actual_status_code = response.status_code
    assert actual_status_code == expected_status_code, (
        f"Wrong status, expected: {expected_status_code}, "
        f"Actual: {actual_status_code}."
    )
    
def assert_response_contains_keys(response_data, expected_keys):
    
    missing_keys = []
    for key in expected_keys:
        if key not in response_data:
            missing_keys.append(key)

    assert not missing_keys, (
        f"missing keys: {missing_keys}."
    )
    