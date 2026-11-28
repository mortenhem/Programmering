import requests
from PIL import Image
from io import BytesIO
import matplotlib.pyplot as plt

class AstronomyImage():
	def __init__(self, rec:dict):
		self.date = rec["date"]
		self.title = rec["title"]
		self.alt = rec["alt"]
		self.hdurl = rec["hdurl"]
	
	def __str__(self):
		return "==============================\n" \
			   "Astronomy Picture Of the Day\n" \
			   "==============================\n" \
			   f"Date: {self.date}\n" \
			   f"Title: {self.title}\n" \
			   f"Description: {self.alt}\n" \
			   f"Image URL:\n{self.hdurl}\n" \
			   
	def show_image(self):
		response = requests.get(self.hdurl)
		image = Image.open(BytesIO(response.content))
		plt.imshow(image)
		plt.axis("off")
		plt.title(self.title)
		plt.show()
	
	
