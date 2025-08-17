import requests

class LeakCheckApiWrapper:

    def __init__(self, base_url: str = "https://leakcheck.io/api/public", api_key: str = "your api key"):
        self.base_url = base_url
        self.api_key = api_key  # API key hardcoded here

    def _request(self, params=None):
        # API expects key in params, not Authorization header
        try:
            response = requests.get(self.base_url, params=params)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as e:
            print(f"Error: {e}")
            return None

    def Check(self, query, query_type: str = "", last=None):
        # Clean phone number query (remove non-digit chars)
        if query_type == "number":
            query = ''.join(filter(str.isdigit, query))

        params = {
            "key": self.api_key,     # 
            "check": query,          #
            "type": query_type       #
        }

        if last is not None:
            params["last"] = last

        return self._request(params=params)

if __name__ == "__main__":
    from pprint import pprint

    leakcheckapi = LeakCheckApiWrapper()

    leakcheck_options = ['phone', 'password', 'email', 'username', 'domain', "auto"]

    option = input("What will you be leakchecking today? (email, username, phone, etc.): ").strip().lower()

    if option not in leakcheck_options:
        print(f"You didn't input a valid leakcheck method. Options: {leakcheck_options}")
    else:
        query = input(f"Enter the {option} you want to check: ").strip()

        result = leakcheckapi.Check(query=query, query_type=option)

        if result:
            pprint(result)
        else:
            print("Failed to fetch leak data.")
