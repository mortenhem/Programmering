from ApiBase import ApiBase
from ApodApi import ApodApi
from AstronomyImage import AstronomyImage
from functions import get_env_property, get_request
import matplotlib.pyplot as plt

def main():

	apikey = get_env_property("nasa_api_key")
	
	# Base url
	url = "https://science.nasa.gov/wp-json/wp/v2/apod-basic"

	params = {"api_key": apikey}		
	
	image_object = ApodApi(url, params)
	data = image_object.getresults()
	
	# Print image information
	print(data)
	
	data.show_image()
	
	
	
	
	
	
	
	
	
	
	"""
	response = requests.get(image_url)
	image = Image.open(BytesIO(response.content))
	plt.imshow(image)
	plt.axis("off")
	plt.show()
	
	#plt.imshow(image)
	#plt.axis("off")
	#plt.show()
	"""
main()
