import { useEffect, useState } from "react";
import Hourly_plots from "../Backend/Visualizations_plots/hourly_plots.png";


export default function HourlyDashboard() {
  const [data, setData] = useState([]);

  useEffect(() => {
    fetch("http://localhost:8000/hourly")
      .then(res => res.json())
      .then(setData);
  }, []);

  return (
    <div>
      <div className="hourly_dashboard_h1">Todays Forecast</div>
      <div className="hourly_dashboard">
          <div className="graph_container_hourly">
            <img src={Hourly_plots} alt="Hourly weather plot" className="graph_image"/>
          </div>
      </div>
    </div>
  );
}