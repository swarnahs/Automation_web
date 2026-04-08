from playwright.sync_api import APIRequestContext

class ApiClient:
    def __init__(self, request: APIRequestContext, base_url: str):
        self.request = request
        self.base_url = base_url
        self.token = ""

    def login_and_get_token(self, username, password):
        response = self.request.post(
            f"{self.base_url}/v1/authentication",
            data={
                "username": username,
                "password": password
            }
        )
        if response.ok:
            body = response.json()
            self.token = body.get("token", "")
        else:
            raise Exception(f"Auth failed. Status: {response.status}")
        return self.token

    def create_learning_instance(self, payload):
        return self.request.post(
            f"{self.base_url}/v1/learning-instances",
            headers={
                "Authorization": f"Bearer {self.token}",
                "Content-Type": "application/json"
            },
            data=payload
        )

    def get_learning_instance(self, instance_id):
        return self.request.get(
            f"{self.base_url}/v1/learning-instances/{instance_id}",
            headers={
                "Authorization": f"Bearer {self.token}"
            }
        )
