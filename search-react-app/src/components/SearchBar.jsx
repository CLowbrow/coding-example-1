import { useState } from "react";

export function SearchBar({ defaultPageSize, isLoading, onSearch }) {
  const [query, setQuery] = useState("");
  const [pageSize, setPageSize] = useState(String(defaultPageSize));

  function handleSubmit(event) {
    event.preventDefault();
    onSearch(query, pageSize);
  }

  return (
    <form className="search-form" onSubmit={handleSubmit}>
      <input
        className="search-input"
        type="text"
        value={query}
        onChange={(event) => setQuery(event.target.value)}
        placeholder="Search fields, or comma-separate terms (e.g. Japan, 100000)"
        aria-label="Search cities"
      />
      <label className="page-size-field">
        <span>Page size</span>
        <input
          className="page-size-input"
          type="number"
          min="1"
          max="100"
          value={pageSize}
          onChange={(event) => setPageSize(event.target.value)}
          aria-label="Page size"
        />
      </label>
      <button className="search-button" type="submit" disabled={isLoading}>
        <span aria-hidden="true">⌕</span>
        <span>Search</span>
      </button>
    </form>
  );
}
