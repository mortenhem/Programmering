
class NearEarthObject():
	def __init__(self, rec):
		self.name = rec["name"]
		self.min_diameter = rec["estimated_diameter"]["meters"]["estimated_diameter_min"] 
		self.close = rec["close_approach_data"][0]["close_approach_date_full"]
		self.miss_distance = rec["close_approach_data"][0]["miss_distance"]["kilometers"]
		self.hazardous = rec["is_potentially_hazardous_asteroid"]
		
	def __str__(self):
		string = f"Name: {self.name}\n" \
				 f"Close approach date: {self.close}\n" \
				 f"Minimum diameter: {self.min_diameter} km\n" \
				 f"Miss distance: {float(self.miss_distance):.1f} km\n" \
				 f"Potentially hazardous: {self.hazardous}"
		return string
		
		
		
