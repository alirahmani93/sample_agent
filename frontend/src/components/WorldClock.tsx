import { useEffect, useState } from "react";

import {
  fetchWorldClocks,
  type WorldClockCity,
} from "../services/worldclockApi";

function formatCityTime(isoString: string): string {
  try {
    const date = new Date(isoString);
    if (Number.isNaN(date.getTime())) {
      return isoString;
    }
    // Format as HH:MM:SS
    return new Intl.DateTimeFormat(undefined, {
      hour: "2-digit",
      minute: "2-digit",
      second: "2-digit",
      hour12: false,
    }).format(date);
  } catch {
    return isoString;
  }
}

function formatCityDate(isoString: string): string {
  try {
    const date = new Date(isoString);
    if (Number.isNaN(date.getTime())) {
      return "";
    }
    // Format as Day, Month Date
    return new Intl.DateTimeFormat(undefined, {
      weekday: "short",
      month: "short",
      day: "numeric",
    }).format(date);
  } catch {
    return "";
  }
}

export function WorldClock() {
  const [cities, setCities] = useState<WorldClockCity[]>([]);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);
  const [updateTime, setUpdateTime] = useState(0);

  // Fetch world clock data once on mount
  useEffect(() => {
    let cancelled = false;

    (async () => {
      try {
        const response = await fetchWorldClocks();
        if (!cancelled) {
          setCities(response.cities);
          setError(null);
        }
      } catch (e) {
        if (!cancelled) {
          setError(
            e instanceof Error ? e.message : "Could not load world clocks"
          );
        }
      } finally {
        if (!cancelled) {
          setLoading(false);
        }
      }
    })();

    return () => {
      cancelled = true;
    };
  }, []);

  // Update displayed time every second for smooth animation
  useEffect(() => {
    const id = window.setInterval(() => {
      setUpdateTime((prev) => prev + 1);
    }, 1000);
    return () => window.clearInterval(id);
  }, []);

  return (
    <section className="panel world-clock-panel" aria-label="World clocks">
      <h2>World Clock</h2>
      {loading && <p className="status loading">Loading world clocks…</p>}
      {error && <p className="status error">{error}</p>}
      {!loading && !error && cities.length > 0 && (
        <div className="world-clock-grid">
          {cities.map((city) => (
            <div key={city.city} className="world-clock-card">
              <div className="clock-city">{city.city}</div>
              <div className="clock-time" key={updateTime}>
                {formatCityTime(city.current_time)}
              </div>
              <div className="clock-date">
                {formatCityDate(city.current_time)}
              </div>
              <div className="clock-offset">
                <span className="offset-label">UTC:</span>
                <span className="offset-value">
                  {city.time_difference_from_utc}
                </span>
              </div>
            </div>
          ))}
        </div>
      )}
    </section>
  );
}