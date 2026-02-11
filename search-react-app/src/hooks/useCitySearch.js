import { useState } from "react";

import { fetchCitiesByQuery } from "../api/citySearchApi";

export function useCitySearch() {
  const [results, setResults] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [error, setError] = useState("");
  const [activeQuery, setActiveQuery] = useState("");

  async function search(query) {
    const normalizedQuery = query.trim();
    setActiveQuery(normalizedQuery);

    if (!normalizedQuery) {
      setResults([]);
      setError("");
      return;
    }

    setIsLoading(true);
    setError("");

    try {
      const data = await fetchCitiesByQuery(normalizedQuery);
      setResults(data);
    } catch {
      setError("Unable to fetch results right now.");
      setResults([]);
    } finally {
      setIsLoading(false);
    }
  }

  return {
    activeQuery,
    error,
    isLoading,
    results,
    search,
  };
}
