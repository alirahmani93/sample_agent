import { useEffect, useState } from "react";

function formatLocalTime(date: Date): string {
  return new Intl.DateTimeFormat(undefined, {
    dateStyle: "medium",
    timeStyle: "medium",
  }).format(date);
}

export function LocalClock() {
  const [now, setNow] = useState(() => new Date());

  useEffect(() => {
    const id = window.setInterval(() => {
      setNow(new Date());
    }, 1000);
    return () => window.clearInterval(id);
  }, []);

  return (
    <section className="panel" aria-label="Local time">
      <h2>Local time</h2>
      <p className="time-value">{formatLocalTime(now)}</p>
      <p className="hint">Updates every second in your browser timezone.</p>
    </section>
  );
}
