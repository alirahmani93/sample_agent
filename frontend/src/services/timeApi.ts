export type TimeResponse = {
  timestamp: string;
};

export async function fetchUtcTime(): Promise<TimeResponse> {
  const response = await fetch("/api/time");
  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }
  const data: unknown = await response.json();
  if (
    typeof data !== "object" ||
    data === null ||
    !("timestamp" in data) ||
    typeof (data as { timestamp: unknown }).timestamp !== "string"
  ) {
    throw new Error("Unexpected response shape from /api/time");
  }
  return { timestamp: (data as TimeResponse).timestamp };
}
