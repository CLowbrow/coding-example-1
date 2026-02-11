import { LoadMoreButton } from "./components/LoadMoreButton";
import { SearchBar } from "./components/SearchBar";
import { SearchResultsTable } from "./components/SearchResultsTable";
import { useCitySearch } from "./hooks/useCitySearch";
import "./styles/app.css";

function App() {
  const {
    activeQuery,
    error,
    hasMore,
    isLoading,
    isLoadingMore,
    pageSize,
    results,
    search,
    loadMore,
  } = useCitySearch();

  return (
    <main className="app-shell">
      <h1 className="app-title">City Search</h1>
      <SearchBar defaultPageSize={pageSize} isLoading={isLoading} onSearch={search} />
      {isLoading ? <p className="results-message">Searching...</p> : null}
      {error ? <p className="results-message error-message">{error}</p> : null}
      {!isLoading && !error ? (
        <SearchResultsTable query={activeQuery} results={results} />
      ) : null}
      {!isLoading && !error && activeQuery && hasMore ? (
        <LoadMoreButton disabled={isLoadingMore} onClick={loadMore} />
      ) : null}
    </main>
  );
}

export default App;
