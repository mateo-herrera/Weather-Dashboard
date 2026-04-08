import { useEffect, useState } from "react";

import raindrop from '../assets/Weather-Icons/raindrop.svg';
import thermometer_high from '../assets/Weather-Icons/thermometer_warmer.svg';
import thermometer_low from '../assets/Weather-Icons/thermometer_colder.svg';

import { getWeatherIcon, getWeathercodeTranslation, F } from "../Backend/components/weathericon_helper.js";


const Days_to_short = {
  Monday: "Mon",
  Tuesday: "Tues",
  Wednesday: "Wed",
  Thursday: "Thurs",
  Friday: "Fri",
  Saturday: "Sat",
  Sunday: "Sun"
}


export function getDayShortened(day){
  if(Days_to_short[day]){
    return Days_to_short[day];
  }else{
    return
  }
}

export default function DailyDashboard({dailyData}) {

  if(!dailyData || dailyData === 0){
    return <div>LOADING........</div>
  }

  return (
    <div>
      <div className="daily_dashboard_h1">Daily Forecast</div>
      <div className="daily_dashboard">
        {dailyData.map((day, index) => (
          <div className="card" key={index}>
            <div className="card_component_day">Day: {getDayShortened(day.day)}</div>
            <img
              src={getWeatherIcon(day.weather_code)}
              alt="weather icon"
              className = "weather_icon"
            />
            <div style={{fontWeight: "900"}}>{getWeathercodeTranslation(day.weather_code)}</div>
            <div className="card_component_handl">
              <img src={thermometer_high} alt="high_temp" className="thermometer_icon"/>
              <span>{day.temperature_2m_max} {F}</span>
            </div>
            <div className="card_component_handl">
              <img src={thermometer_low} alt="high_temp" className="thermometer_icon"/>
              <span>{day.temperature_2m_min} {F}</span>
            </div>
            <div className="card_component_wind_precp">
              <span>Hrs of Precip: {day.precipitation_hours}</span>
              <img src={raindrop} alt="rain" className="rain_drop_icon"/>
            </div>
            <div className="card_component_wind_precp">
              Max Wind: {day.wind_speed_10m_max} MPH
            </div>
          </div>
        ))}
      </div>
    </div>
  );
}