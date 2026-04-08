import sunny from "../../assets/Weather-Icons/sunny.svg";
import cloudy from "../../assets/Weather-Icons/cloudy.svg";
import fog from "../../assets/Weather-Icons/fog.svg";
import drizzle from "../../assets/Weather-Icons/drizzle.svg";
import rain from "../../assets/Weather-Icons/rain.svg";
import rain_heavy from "../../assets/Weather-Icons/rain_heavy.svg";
import hail from "../../assets/Weather-Icons/hail.svg";
import showers from "../../assets/Weather-Icons/showers.svg";
import snow from "../../assets/Weather-Icons/snow.svg";
import extreme_snow from "../../assets/Weather-Icons/extreme_snow.svg";
import thunder from "../../assets/Weather-Icons/thunderstorms.svg";
import thunder_hail from "../../assets/Weather-Icons/thunderstorms.svg";

export const F = "\u2109";

const weatherImages = {
  // Clear & Cloud
  0: sunny,
  1: cloudy,
  2: cloudy,
  3: cloudy,

  // Fog
  45: fog,
  48: fog,

  // Drizzle
  51: drizzle,
  53: drizzle,
  55: drizzle,

  // Freezing drizzle
  56: hail,
  57: hail,

  // Rain
  61: rain,
  63: rain,
  65: rain_heavy,

  // Freezing rain
  66: hail,
  67: hail,

  // Snow
  71: snow,
  73: snow,
  75: extreme_snow,
  77: snow,

  // Rain showers
  80: showers,
  81: showers,
  82: rain_heavy,

  // Snow showers
  85: snow,
  86: extreme_snow,

  // Thunderstorm
  95: thunder,
  96: thunder_hail,
  99: thunder_hail,
};

const weather_translation ={

  // Clear & Cloud
  0: "Sunny",
  1: "Cloudy",
  2: "Cloudy",
  3: "Cloudy",

  // Fog
  45: "Foggy",
  48: "Foggy",

  // Drizzle
  51: "Drizzly",
  53: "Drizzly",
  55: "Drizzly",

  // Freezing drizzle
  56: "Hail",
  57: "Hail",

  // Rain
  61: "Rain",
  63: "Rain",
  65: "Heavy Rain",

  // Freezing rain
  66: "Hail",
  67: "Hail",

  // Snow
  71: "Snow",
  73: "Snow",
  75: "Extreme Snowfall",
  77: "Snowfall",

  // Rain showers
  80: "Showers",
  81: "Showers",
  82: "Heavy Rain",

  // Snow showers
  85: "Snowfall",
  86: "Extreme Snowfall",

  // Thunderstorm
  95: "Thunder",
  96: "Thunder & Hail",
  99: "Thunder & Hail",
};

export function getWeatherIcon(code) {
  if (weatherImages[code]) {
    return weatherImages[code];
  } else {
    return cloudy;
  }
}

export function getWeathercodeTranslation(code){
  if(weather_translation[code]){
    return weather_translation[code];
  }else{
    return "Error"
  }
}