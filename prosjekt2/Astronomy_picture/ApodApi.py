from ApiBase import ApiBase
from AstronomyImage import AstronomyImage

class ApodApi(ApiBase):
	def __init__(self, url, params):
		super().__init__(url, params)
		
	def getresults(self):
		parser = self.getrequest()
		image_today = parser[0]
		return AstronomyImage(image_today)
