import json

def parse_response(response):
    try:
        response = response.strip()
        
        if response.startswith("```json"):
            response = response.replace("```json", "", 1)

        if response.startswith("```"):
            response = response.replace("```", "", 1)

        if response.endswith("```"):
            response = response[:-3]
        response = response.strip()

        data = json.loads(response)
        return data["recommendations"]

    except Exception as e:
        print("=" * 50)
        print("Parser Error")
        print(e)
        print(response)
        print("=" * 50)
        return []