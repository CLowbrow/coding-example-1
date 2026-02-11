import { useState } from "react";

export function SearchBar({ isLoading, onSearch }) {
  const [query, setQuery] = useState("");

  function handleSubmit(event) {
    event.preventDefault();
    onSearch(query);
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
      <button className="search-button" type="submit" disabled={isLoading}>
        <span aria-hidden="true">⌕</span>
        <span>Search</span>
      </button>
    </form>
  );
}
