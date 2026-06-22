import requests

class APIClient:

    @staticmethod
    def post(url, **kwargs):
        return requests.post(
            url,
            **kwargs
        )
