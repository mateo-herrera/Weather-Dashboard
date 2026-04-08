## Project Information
    Weather Dashboard with three screens daily, hourly, and home which rotate.
    -Location is set to Lewisburg PA (api_url in WeatherAPI.py)

## Libraries
    Python 3.14.2
    -- Frontend
        -React
    -- Backend
        -FastAPI
        -requests
        -pandas
        -json
        -Seaborn
        -matplotlib

## Launching APP
    - python Launcher.py (WEATHER_DASHBOARD/src)

## Running Frontend
    --In Weather_Dashboard dir
        -npm run dev

## Running backend
    --In Weather_Dashboard/src/Backend
        -python -m uvicorn main:app --reload

## Daily Dashboard
    -Displays Day
    -Displays weather code
    -Displays high temp & low temp
    -Displays hourly precip
    -Displays Max Windspeed

## Hourly Dashboard
    -Displays lineplot time vs. temp & apparent temp
    -Displays lineplot of time vs. snowfall
    -Displays lineplot of time vs. visibility
    -Display rain prob



## Home Dashboard
    -Displays lineplot time vs. temp & apparent temp
    -Displays current time and Date
    -Displays Daily card for the day

## SVG weather icons
    https://github.com/basmilius/weather-icons

## Background SVG images
    https://www.svgbackgrounds.com/set/free-svg-backgrounds-and-patterns/

## API Data
    https://api.open-meteo.com