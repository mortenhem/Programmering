from functions import get_secret, get_request
from ApiBase import ApiBase
from NeoApi import NeoApi
from NearEarthObject import NearEarthObject
import datetime
import os
import sys
import time


def main():
	"""
	This program prints Information about near earth asteroids
	between start_date and end_date:
	
	User input:
	-Year
	-Month
	-Day
	-Number of days forward
	
	User can choose to print all information about the objects found:
	-Name
	-Close approach date	
	-Minimum diameter
	-Miss distance
	-Potentially hazardous
	
	or user can choose to print potentially hazardous asteroids and their miss distance
	-Potentially hazardous
	-Miss distance
	
	https://api.nasa.gov/
	"""
	# Get api-key
	api_key = get_secret("nasa", "api-key")

	# Base url
	url = "https://api.nasa.gov/neo/rest/v1/feed?"
	
	os.system("clear")
	print("===========================")
	print("Near Earth Asteroid Search")
	print("===========================")
	
	k = 0
	print("Choose start date")
	while k == 0:	
		try:
			year_ = input("Year: ")
			year = int(year_)
		except ValueError:
			print(f"Year needs to be a number. {year_} is not a number.")
			continue
			
		try:
			month_ = input("Month: ")
			month = int(month_)
		except ValueError:
			print(f"Please provide a number. {month_} is not a number.")
			continue
		
		try:
			day_ = input("Day: ")
			day = int(day_)
		except ValueError:
			print(f"Please provide a number. {day_} is not a number.")
			continue
		
		try:
			days_forward_ = input("Choose number of days forward: ")
			days_forward = int(days_forward_)
		except ValueError:
			print(f"Please provide a number. {days_forward_} is not a number.")
			continue
		
		try:
			start_date = datetime.datetime(year, month, day)
			end_date = datetime.timedelta(days_forward)
		except ValueError:
			print("Invalid date")
			continue
		k = 1
		
		max_days_forward = False
	
		if start_date > datetime.datetime.now():
			start_date = datetime.datetime.now()
			
		if days_forward == 0:
			start_date = datetime.datetime(year, month, day)
			if start_date > datetime.datetime.now():
				start_date = datetime.datetime.now()
			end_date = start_date
			
		elif days_forward > 7:
			max_days_forward = True
			days_forward = 7
			start_date = datetime.datetime(year, month, day)
			if start_date > datetime.datetime.now():
				start_date = datetime.datetime.now()
			end_date = start_date + datetime.timedelta(days_forward)
			if end_date > datetime.datetime.now():
				end_date = datetime.datetime.now()
		else:
			start_date = datetime.datetime(year, month, day)
			if start_date > datetime.datetime.now():
				start_date = datetime.datetime.now()
			end_date = start_date + datetime.timedelta(days_forward)
			if end_date > datetime.datetime.now():
				end_date = datetime.datetime.now()
		
	
		time.sleep(1)
		if max_days_forward:
			print(f"Maximum number of days in date interval is 7. End date changed to {end_date.date()}")
		print(f"Date interval provided:\n{start_date.date()}  -  {end_date.date()}")
			
			
	time.sleep(1)
	print("Searching for asteroids..\n")
	time.sleep(1)
	
	# Parameters
	params = {
		"start_date": start_date,
		"end_date": end_date,
		"api_key": api_key
	}

	# Create object and fetch data
	NeoApi_object = NeoApi(url, params)
	data = NeoApi_object.getresults()
	number_of_asteroids = len(data)
	
	print(f"{number_of_asteroids} asteroids found!\n\n")
	if number_of_asteroids == 0:
		sys.exit()
	
	hazardous_ = []
	for asteroid in data:
		if asteroid.hazardous:
			hazardous_.append(asteroid)
	j = 0
	while j == 0:
		print("Enter number")
		print("1 - List all asteroids")
		print("2 - Closest distance")
		print("3 - List potentially hazardous asteroids")
		print("Enter - Exit")
		input_ = input("> ")
		
		if input_ == str(1):
			os.system("clear")
			print("\n")
			print("Listing all asteroids.\n")
			time.sleep(1.5)
			print("=======================================")
			for object in data:
				print(f"{object}\n")	
			print("=======================================")
		
		if input_ == str(2):
			close_index = 0
			closest = data[close_index].miss_distance
			os.system("clear")
			print("\n")
			print("Finding closest asteroid..\n")
			time.sleep(1.5)
			for index, asteroid in enumerate(data):
				dist = asteroid.miss_distance
				if dist < closest:
					closest = dist
					close_index = index
					
			#print("Closest asteroid\n")
			print("=======================================")
			print(data[close_index])
			print("=======================================")
			print("\n")
			
		if input_ == str(3):
			os.system("clear")
			print("\n")
			print(f"{len(hazardous_)} potentially hazardous asteroids found!\n")
			time.sleep(1.5)
			print("=======================================")
			for asteroid in hazardous_:
				print(asteroid);print("\n")	
			print("=======================================")
			
		if input_ == "":
			sys.exit()
		
if __name__=="__main__":	
	main()
	
