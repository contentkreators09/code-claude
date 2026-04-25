import requests

class ClaudeAPI:
    def __init__(self, api_key):
        self.api_key = api_key
        self.base_url = "https://api.claude.com"

    def send_request(self, input_text):
        response = requests.post(
            f"{self.base_url}/process",
            json={"input": input_text},
            headers={"Authorization": f"Bearer {self.api_key}"}
        )
        return response.json()


if __name__ == '__main__':
    api_key = 'your_api_key'
    claude = ClaudeAPI(api_key)
    response = claude.send_request('Hello, Claude!')
    print(response)