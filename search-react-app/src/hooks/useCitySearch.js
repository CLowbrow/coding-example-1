import { useState } from "react";

import { fetchCitiesPage } from "../api/citySearchApi";

const DEFAULT_PAGE_SIZE = 25;

function normalizePageSize(rawValue) {
  const parsed = Number.parseInt(rawValue, 10);
  if (Number.isNaN(parsed) || parsed <= 0) {
    return DEFAULT_PAGE_SIZE;
  }

  return Math.min(parsed, 100);
}

export function useCitySearch() {
  const [results, setResults] = useState([]);
  const [isLoading, setIsLoading] = useState(false);
  const [isLoadingMore, setIsLoadingMore] = useState(false);
  const [error, setError] = useState("");
  const [activeQuery, setActiveQuery] = useState("");
  const [nextCursor, setNextCursor] = useState(null);
  const [hasMore, setHasMore] = useState(false);
  const [pageSize, setPageSize] = useState(DEFAULT_PAGE_SIZE);

  async function search(query, rawPageSize) {
    const normalizedQuery = query.trim();
    const normalizedPageSize = normalizePageSize(rawPageSize);

    setActiveQuery(normalizedQuery);
    setPageSize(normalizedPageSize);

    if (!normalizedQuery) {
      setResults([]);
      setError("");
      setHasMore(false);
      setNextCursor(null);
      return;
    }

    setIsLoading(true);
    setError("");

    try {
      const data = await fetchCitiesPage({
        query: normalizedQuery,
        limit: normalizedPageSize,
      });

      setResults(data.results);
      setHasMore(Boolean(data.pagination.has_more));
      setNextCursor(data.pagination.next_cursor);
    } catch {
      setError("Unable to fetch results right now.");
      setResults([]);
      setHasMore(false);
      setNextCursor(null);
    } finally {
      setIsLoading(false);
    }
  }

  async function loadMore() {
    if (!activeQuery || !nextCursor || !hasMore || isLoadingMore) {
      return;
    }

    setIsLoadingMore(true);
    setError("");

    try {
      const data = await fetchCitiesPage({
        query: activeQuery,
        limit: pageSize,
        cursor: nextCursor,
      });

      setResults((previous) => [...previous, ...data.results]);
      setHasMore(Boolean(data.pagination.has_more));
      setNextCursor(data.pagination.next_cursor);
    } catch {
      setError("Unable to load more results right now.");
    } finally {
      setIsLoadingMore(false);
    }
  }

  return {
    activeQuery,
    error,
    hasMore,
    isLoading,
    isLoadingMore,
    pageSize,
    results,
    search,
    loadMore,
  };
}
