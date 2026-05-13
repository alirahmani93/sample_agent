export type ReverseStringResponse = {
  original: string;
  reversed: string;
};

export async function fetchReverseString(
  text: string
): Promise<ReverseStringResponse> {
  const response = await fetch(`/api/reverse/${encodeURIComponent(text)}`);
  if (!response.ok) {
    throw new Error(`Request failed with status ${response.status}`);
  }
  const data: unknown = await response.json();
  if (
    typeof data !== "object" ||
    data === null ||
    !("original" in data) ||
    !("reversed" in data) ||
    typeof (data as { original: unknown }).original !== "string" ||
    typeof (data as { reversed: unknown }).reversed !== "string"
  ) {
    throw new Error("Unexpected response shape from /api/reverse");
  }
  return {
    original: (data as ReverseStringResponse).original,
    reversed: (data as ReverseStringResponse).reversed,
  };
}