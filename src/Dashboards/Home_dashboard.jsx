import { useState, useEffect } from "react";

import raindrop from '../assets/Weather-Icons/raindrop.svg';
import thermometer_high from '../assets/Weather-Icons/thermometer_warmer.svg';
import thermometer_low from '../assets/Weather-Icons/thermometer_colder.svg';

import { getWeatherIcon, getWeathercodeTranslation, F } from "../Backend/components/weathericon_helper.js";

import Week_plots from "../Backend/Visualizations_plots/Week_plots.png";

export default function HomeDashboard({dailyData, hourlyData}) {

  const todayDate = new Date().toISOString().split("T")[0];
  const todayDaily = dailyData.find(d => d.time === todayDate);
  const currentHour = hourlyData.find(h => h.time.startsWith(todayDate)); // first hourly entry for today
  if (!todayDaily || todayDaily.length === 0) {
    return <div>Loading...</div>;
  }

  
  const [timeNow, setTimeNow] = useState(new Date().toLocaleTimeString());

  useEffect(() => {
    const timer = setInterval(() => {
      setTimeNow(new Date().toLocaleTimeString());
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  return (
    <div className="home_dashboard">
      <div className="time_currentday_card"style={{placeItems: "center"}}>
        <div className="card" style={{background: "#ffb254", height: "24rem", gap: "8px"}}>
        <div className="card_time" >
          <span>{timeNow}</span>
        </div>
          <div className="card_component_day" style={{background: "#d59342"}}>TODAY</div>
            <img
              src={getWeatherIcon(todayDaily.weather_code)}
              alt="weather icon"
              className = "weather_icon"
            />
            <div style={{fontWeight: "900"}}>{getWeathercodeTranslation(todayDaily.weather_code)}</div>
            <div className="card_component_handl" style={{background: "#ffc987"}}>
              <img src={thermometer_high} alt="high_temp" className="thermometer_icon"/>
              <span>{todayDaily.temperature_2m_max} {F}</span>
            </div>
            <div className="card_component_handl"style={{background: "#ffc987"}}>
              <img src={thermometer_low} alt="high_temp" className="thermometer_icon"/>
              <span>{todayDaily.temperature_2m_min} {F}</span>
            </div>
            <div className="card_component_wind_precp"style={{background: "#ffc987"}}>
              <span>Hrs of Precip: {todayDaily.precipitation_hours}</span>
              <img src={raindrop} alt="rain" className="rain_drop_icon"/>
            </div>
            <div className="card_component_wind_precp"style={{background: "#ffc987"}}>
              Max Wind: {todayDaily.wind_speed_10m_max} MPH
            </div>
        </div>
      </div>
      <div className="graph_container">
        <img src={Week_plots} alt="Weekly weather plot" className="graph_image"/>
      </div>
    </div>
  );
}