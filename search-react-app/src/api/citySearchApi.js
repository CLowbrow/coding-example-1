const SEARCH_ENDPOINT = "/api/cities/search";

export async function fetchCitiesByQuery(query) {
  const params = new URLSearchParams({ q: query });
  const response = await fetch(`${SEARCH_ENDPOINT}?${params.toString()}`);

  if (!response.ok) {
    throw new Error("Failed to fetch city search results.");
  }

  const payload = await response.json();
  return payload.results ?? [];
}
