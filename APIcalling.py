
import yaml
import json
import requests

# Load YAML config
with open("config.yaml", "r") as file:
    config = yaml.safe_load(file)

api_key = config["api_key"]
city = config["city"]
api_url = config["api_url"]
save_file = config["save_file"]

print(f"Getting weather for: {city}")

# Call the API with key + params
params = {
    "key": api_key,
    "q": city
}

try:
    response = requests.get(api_url, params=params)
    response.raise_for_status()
    data = response.json()  # parse JSON response

    # Print temperature + condition
    current = data.get("current", {})
    temp = current.get("temp_c")
    cond = current.get("condition", {}).get("text")
    print(f"Temperature: {temp}°C, Condition: {cond}")

    # Save full response as JSON
    with open(save_file, "w") as f:
        json.dump(data, f, indent=4)

    print(f"Saved JSON to {save_file}")

    # Load JSON back and print again
   

except requests.exceptions.RequestException as e:
    print("API call failed:", e)
