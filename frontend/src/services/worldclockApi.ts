export interface WorldClockCity {
  city: string;
  timezone: string;
  current_time: string;
  utc_offset: string;
  time_difference_from_utc: string;
}

export interface WorldClockResponse {
  timestamp: string;
  cities: WorldClockCity[];
}

export async function fetchWorldClocks(): Promise<WorldClockResponse> {
  const response = await fetch("/api/worldclock");
  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }
  const data: unknown = await response.json();

  // Validate response shape
  if (
    typeof data !== "object" ||
    data === null ||
    !("timestamp" in data) ||
    !("cities" in data) ||
    typeof (data as { timestamp: unknown }).timestamp !== "string" ||
    !Array.isArray((data as { cities: unknown }).cities)
  ) {
    throw new Error("Unexpected response shape from /api/worldclock");
  }

  const cities = (data as { cities: unknown[] }).cities;
  for (const city of cities) {
    if (
      typeof city !== "object" ||
      city === null ||
      !("city" in city) ||
      !("timezone" in city) ||
      !("current_time" in city) ||
      !("utc_offset" in city) ||
      !("time_difference_from_utc" in city) ||
      typeof (city as { city: unknown }).city !== "string" ||
      typeof (city as { timezone: unknown }).timezone !== "string" ||
      typeof (city as { current_time: unknown }).current_time !== "string" ||
      typeof (city as { utc_offset: unknown }).utc_offset !== "string" ||
      typeof (city as { time_difference_from_utc: unknown })
        .time_difference_from_utc !== "string"
    ) {
      throw new Error("Invalid city item in worldclock response");
    }
  }

  return {
    timestamp: (data as WorldClockResponse).timestamp,
    cities: cities as WorldClockCity[],
  };
}