import requests
import json

def test_api():
    url = "http://127.0.0.1:8000/chat/"
    
    # Payload for the request
    data = {
        "message": "I have only milk, oats, greek yogurt, almonds . What can I make?",
        "thread_id": "api_test_user"
    }
    
    print(f"Sending POST request to {url}...")
    
    try:
        response = requests.post(url, json=data)
        
        if response.status_code == 200:
            print("\n✅ Success!")
            print(f"Response from Chef: {response.json().get('response')}")
        else:
            print(f"\n❌ Error: Status Code {response.status_code}")
            print(f"Response body: {response.text}")
            
    except Exception as e:
        print(f"\n❌ Connection Error: {str(e)}")
        print("Make sure your Django server is running (python manage.py runserver)")

if __name__ == "__main__":
    test_api()
