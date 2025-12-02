from cityiq_client import CityIQClient

# Replace these with your CityIQ API credentials
API_KEY = "PublicAccess"
API_SECRET = "qPKIadEsoHjyh226Snz7"

client = CityIQClient(API_KEY, API_SECRET)
client.save_assets()
