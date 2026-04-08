import { useState, useEffect } from "react";
import DailyDashboard from "./Dashboards/Daily_dashboard";
import HomeDashboard from "./Dashboards/Home_dashboard";
import HourlyDashboard from "./Dashboards/Hourly_dashboard";

import "./App.css";

const Dashboards = [HomeDashboard, HourlyDashboard, DailyDashboard];

function DashboardRotator({ dailyData, hourlyData }) {
  const [index, setIndex] = useState(0);
  const [fade, setFade] = useState(true);

  useEffect(() => {
    const interval = setInterval(() => {
      setFade(false);

      setTimeout(() => {
        setIndex((prev) => (prev + 1) % Dashboards.length);
        setFade(true);
      }, 1000); // same as CSS transition time
    }, 10000);

    return () => clearInterval(interval);
  }, []);

  const CurrentDashboard = Dashboards[index];

  return <CurrentDashboard dailyData={dailyData} hourlyData={hourlyData}/>;
}

export default function App() {
  const [dailyData, setDailyData] = useState([]);
  const [hourlyData, setHourlyData] = useState([]);

  useEffect(() => {

    const fetchWeather = () => {

      fetch("http://localhost:8000/daily")
        .then(res => res.json())
        .then(setDailyData);

      fetch("http://localhost:8000/hourly")
        .then(res => res.json())
        .then(setHourlyData);

    };

    // fetch immediately when app loads
    fetchWeather();

    // refresh every 30 minutes
    const interval = setInterval(fetchWeather, 1800000);

    return () => clearInterval(interval);

  }, []);


  return (
    <div className= "outer_wrapper">
      <div className="app_container">
        <div className={'fade ${fade ? "show" : "hide"}'}>
          <DashboardRotator dailyData={dailyData} hourlyData={hourlyData}/>
        </div>
      </div>
    </div>
  );
}