import time
import os
import pytest

def test_learning_instance_api(api_client):
    username = os.environ.get("AA_USERNAME", "dummy-user")
    password = os.environ.get("AA_PASSWORD", "dummy-pass")

    try:
        token = api_client.login_and_get_token(username, password)
        assert token != ""
    except Exception as e:
        pytest.skip(f"Skipping UC3 API test due to authentication error: {e}")

    payload = {
        "name": f"Test_Instance_Py_{int(time.time())}",
        "documentType": "INVOICES",
        "provider": "AARI",
        "description": "Python API Test Instance"
    }

    start_time = time.time()
    
    # Create Instance
    create_res = api_client.create_learning_instance(payload)
    duration = (time.time() - start_time) * 1000
    
    assert create_res.status in [200, 201]
    assert duration < 5000, "Response time > 5000ms"

    create_body = create_res.json()
    assert 'id' in create_body
    assert create_body.get('name') == payload['name']

    # Validate GET request
    get_res = api_client.get_learning_instance(create_body['id'])
    assert get_res.ok

    get_body = get_res.json()
    assert get_body.get('id') == create_body['id']
    status = get_body.get('status', '').upper()
    assert status in ["CREATED", "ACTIVE", "SUCCESS"]
