from functions import get_secret, get_request
from ApiBase import ApiBase
from NeoApi import NeoApi
from NearEarthObject import NearEarthObject


def main():
	"""
	This program prints out the following information about near earth asteroids
	between start_date and end_date:
	
	-Name
	-Close approach date	
	-Minimum diameter
	-Miss distance
	-Potentially hazardous
		
	https://api.nasa.gov/
	"""
	# Get api-key
	api_key = get_secret("nasa", "api-key")

	# Base url
	url = "https://api.nasa.gov/neo/rest/v1/feed?"

	# Parameters
	params = {
		"start_date": "2020-01-01",
		"end_date": "2020-01-01",
		"api_key": api_key
	}

	# Create object and fetch data
	NeoApi_object = NeoApi(url, params)
	data = NeoApi_object.getresults()
	
	for object in data:
		print(f"{object}\n")
	
	
main()
	
