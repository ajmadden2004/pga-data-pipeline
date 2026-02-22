import requests
import json
import os
from dotenv import load_dotenv

load_dotenv()

# ============================================================================
# Configuration
# ============================================================================
API_KEY = os.getenv("SPORTS_API_KEY")
BASE_URL = "https://api.sportsdata.io/api/golf/json"
OUTPUT_FILE = "players.json"

# ============================================================================
# Fetch Players Data
# ============================================================================
def fetch_players():
    """
    Fetch all players from the Golf API and save to JSON file.
    """
    url = f"{BASE_URL}/Players"
    
    headers = {
        "Ocp-Apim-Subscription-Key": API_KEY
    }
    
    params = {
        "format": "json"
    }
    
    try:
        print(f"Fetching players from: {url}")
        response = requests.get(url, headers=headers, params=params)
        
        # Check for successful response
        if response.status_code == 200:
            players_data = response.json()
            
            # Save to JSON file
            with open(OUTPUT_FILE, 'w') as f:
                json.dump(players_data, f, indent=2)
            
            print(f"✓ Successfully downloaded {len(players_data)} players")
            print(f"✓ Data saved to {OUTPUT_FILE}")
            return True
        
        else:
            print(f"✗ Error: Status code {response.status_code}")
            print(f"Response: {response.text}")
            return False
    
    except requests.exceptions.RequestException as e:
        print(f"✗ Request error: {e}")
        return False
    except json.JSONDecodeError as e:
        print(f"✗ JSON decode error: {e}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {e}")
        return False

if __name__ == "__main__":
    fetch_players()
