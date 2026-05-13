import { useEffect, useState } from "react";

import { fetchUtcTime } from "../services/timeApi";

function formatUtcLabel(iso: string): string {
  const date = new Date(iso);
  if (Number.isNaN(date.getTime())) {
    return iso;
  }
  // dateStyle/timeStyle cannot be combined with timeZoneName per Intl rules; use explicit fields.
  return new Intl.DateTimeFormat(undefined, {
    timeZone: "UTC",
    year: "numeric",
    month: "short",
    day: "numeric",
    hour: "numeric",
    minute: "numeric",
    second: "numeric",
    timeZoneName: "short",
  }).format(date);
}

export function BackendUtcTime() {
  const [utcIso, setUtcIso] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const { timestamp } = await fetchUtcTime();
        if (!cancelled) {
          setUtcIso(timestamp);
          setError(null);
        }
      } catch (e) {
        if (!cancelled) {
          setError(e instanceof Error ? e.message : "Could not load server time");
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

  return (
    <section className="panel" aria-label="Server UTC time">
      <h2>Server UTC</h2>
      {loading && <p className="status loading">Loading…</p>}
      {error && <p className="status error">{error}</p>}
      {!loading && !error && utcIso && (
        <>
          <p className="time-value">{formatUtcLabel(utcIso)}</p>
          <p className="hint">Raw ISO: {utcIso}</p>
        </>
      )}
    </section>
  );
}
