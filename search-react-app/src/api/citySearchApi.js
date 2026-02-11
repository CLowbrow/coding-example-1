const SEARCH_ENDPOINT = "/api/cities/search";

export async function fetchCitiesPage({ query, limit, cursor = null }) {
  const params = new URLSearchParams({
    q: query,
    limit: String(limit),
  });

  if (cursor) {
    params.set("cursor", cursor);
  }

  const response = await fetch(`${SEARCH_ENDPOINT}?${params.toString()}`);

  if (!response.ok) {
    throw new Error("Failed to fetch city search results.");
  }

  const payload = await response.json();

  return {
    results: payload.results ?? [],
    pagination: payload.pagination ?? {
      has_more: false,
      limit,
      next_cursor: null,
    },
  };
}
