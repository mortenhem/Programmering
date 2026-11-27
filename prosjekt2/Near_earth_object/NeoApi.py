from ApiBase import ApiBase
from NearEarthObject import NearEarthObject

class NeoApi(ApiBase):
	def __init__(self, url:str, params:dict):
		super().__init__(url, params)
		
	def getresults(self):
		data = []	# NearEarthObject data	
		dates = []	
	
		parser = self.getrequest()
		neo = parser["near_earth_objects"]	# Pick out data from key "near_earth_objects"

		# Append and sort dates
		for key in neo.keys():
			dates.append(key)
		dates = sorted(dates)
		
		# Find number of near earth objects for each date
		for date in dates:
			number_of_objects = len(neo[date])	# Number of objects in date entry
						
			# Create NearEarthObject for every object
			for k in range(number_of_objects):
				object = (neo[date][k])
				
				data.append(NearEarthObject(object))
	
		return data

