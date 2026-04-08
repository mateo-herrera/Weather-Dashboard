import requests
import json
import pandas as pd
import time

from Visualizations import main_weekly_plot
from Hourly_visualizatons import main_hourly_lineplot


api_url= "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&daily=weather_code,temperature_2m_max,temperature_2m_min,precipitation_hours,wind_speed_10m_max&hourly=temperature_2m,relative_humidity_2m,snowfall,showers,snow_depth,rain,precipitation,precipitation_probability,apparent_temperature,visibility,wind_speed_10m,cloud_cover,weather_code,wind_gusts_10m&wind_speed_unit=mph&temperature_unit=fahrenheit&precipitation_unit=inch"



#Gets the data from the api
def get_response():

    response = requests.get(api_url)

    #Error
    if (response.status_code != 200):
        print(f"Error: getting a response\nStatus_code:{response.status_code}")
        return 0,0, response
    #Not Error
    else:
        data = response.json()
        #Convert raw data to DF
        hourly_weather_df, daily_weather_df = convert_to_DF(raw_data=data)
    return hourly_weather_df, daily_weather_df, response

#Converts the data from a dict to a dataframe
def convert_to_DF(raw_data : dict):
    #print(raw_data.keys())
    #print(f'Hourly:\n{raw_data["hourly"].keys()}')
    #print(f'Hourly_units:\n{raw_data["hourly"].keys()}')

    hourly = raw_data["hourly"]
    hourly_weather_df = pd.DataFrame.from_dict(hourly)

    hourly_weather_df["time"]= pd.to_datetime(hourly_weather_df["time"], )
    hourly_weather_df["day"] = hourly_weather_df["time"].dt.day_name()

    #Downcast to make smaller file size
    for col in hourly_weather_df.select_dtypes('float').columns:
        hourly_weather_df[col] = pd.to_numeric(hourly_weather_df[col], downcast='float')
    for col in hourly_weather_df.select_dtypes('integer').columns:
        hourly_weather_df[col] = pd.to_numeric(hourly_weather_df[col], downcast='integer')

    hourly_weather_df["visibility"] = hourly_weather_df["visibility"]/5280

    #print(hourly_weather_df.info())

    #print(hourly_weather_df.head(10))
    #Put DF into csv
    hourly_weather_df.to_csv("./Data/Hourly_Weather_Data.csv" ,index=False)

    hourly_units = raw_data["hourly_units"]
    #Put units into json file
    with open("hourly_units.json", "w") as f:
        json.dump(hourly_units, f)
    
    daily = raw_data["daily"]
    daily_weather_df = pd.DataFrame.from_dict(daily)

    daily_weather_df["time"]= pd.to_datetime(daily_weather_df["time"])
    daily_weather_df["day"] = daily_weather_df["time"].dt.day_name()

    #Downcast to make smaller file size
    for col in daily_weather_df.select_dtypes('float').columns:
        daily_weather_df[col] = pd.to_numeric(daily_weather_df[col], downcast='float')
    for col in daily_weather_df.select_dtypes('integer').columns:
        daily_weather_df[col] = pd.to_numeric(daily_weather_df[col], downcast='integer')

    daily_weather_df.to_csv("./Data/Daily_Weather_Data.csv" ,index=False)


    daily_units = raw_data["daily_units"]
    with open("daily_units.json", "w") as f:
        json.dump(daily_units, f)

    print(daily_weather_df.head(10))
    print(daily_weather_df.info())

    return hourly_weather_df, daily_weather_df





#Main function to retrieve,format, and plot data every hour
def main():

    while True:
        hourly_weather_df, daily_weather_df, response = get_response()
        main_weekly_plot()
        main_hourly_lineplot()
        print("Refreshed Data")
        time.sleep(3600)
        


