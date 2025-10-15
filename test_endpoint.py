import requests
import json

# --- CONFIGURATION ---
# IMPORTANT: Make sure this secret matches the USER_SECRET in your .env file
USER_SECRET = "9643120839@m"

# This is the URL of your running server
API_ENDPOINT_URL = "http://127.0.0.1:8000/api-endpoint"

# This is a sample request, just like your instructor would send
test_payload ={
  "email": "test@example.com",
  "secret": "9643120839@m",
  "task": "color-box-demo",
  "round": 2,
  "nonce": "rnd2-color-xyz",
  "brief": "Add a dynamic text label below the box showing 'Current color: <color>' and a 'Random' button that picks a random color. Keep design and README consistent with round 1.",
  "checks": [
    "Label updates correctly",
    "Random button works",
    "README updated for new feature"
  ],
  "attachments": [],
    # This is a fake URL for testing purposes
    "evaluation_url": "https://webhook.site/16271d26-ffe6-4b0f-ae90-8486fc590894" 
}

# --- SCRIPT ---
def run_test():
    """Sends the test payload to the running server."""
    print(f"▶️  Sending test request to: {API_ENDPOINT_URL}")
    try:
        response = requests.post(
            API_ENDPOINT_URL, 
            headers={"Content-Type": "application/json"},
            data=json.dumps(test_payload)
        )
        
        if response.status_code == 200:
            print("✅ Request sent successfully!")
            print("Server responded:", response.json())
            print("\n👀 Now, check the terminal where your server is running.")
            print("You should see it creating the app and a new GitHub repo!")
        else:
            print(f"❌ Error: Server responded with status code {response.status_code}")
            print("Response:", response.text)
            
    except requests.exceptions.ConnectionError:
        print("❌ Connection Error: Could not connect to the server.")
        print("Is your uvicorn server running in another terminal?")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

if __name__ == "__main__":
    # if USER_SECRET == "9643120839@m":
    #     print("🛑 PLEASE UPDATE THE `USER_SECRET` VARIABLE IN THIS SCRIPT BEFORE RUNNING!")
    # else:
        run_test()
