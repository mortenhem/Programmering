from abc import ABC, abstractmethod
import requests
import json

class ApiBase(ABC):
	def __init__(self, url, params):
		self.url = url
		self.params = params
		
	@abstractmethod
	def getresults(self):
		pass
	
	def getrequest(self):
		response = requests.get(self.url, self.params)
		if response.status_code == 200:
			data = response.text
			return json.loads(response.text)
		else:
			raise SystemError(f"Failed to retrieve data. Status code {response.status_code}")
	
