
import requests
import yaml
import json

# Step 1: Read YAML config file
try:
    with open("config2.yaml", "r") as file:
        config = yaml.safe_load(file)

    api_url = config["api_url"]
    output_file = config["output_file"]

except Exception as e:
    print("Error reading config file:", e)
    exit()

# Step 2: Call API
try:
    response = requests.get(api_url)
    response.raise_for_status()   # check for HTTP errors
    data = response.json()

except Exception as e:
    print("Error calling API:", e)
    exit()

# Step 3: Save API response to JSON file
try:
    with open(output_file, "w") as file:
        json.dump(data, file, indent=4)

    print("API data saved successfully to", output_file)

except Exception as e:
    print("Error saving JSON file:", e)