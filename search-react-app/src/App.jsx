import { SearchBar } from "./components/SearchBar";
import { SearchResultsTable } from "./components/SearchResultsTable";
import { useCitySearch } from "./hooks/useCitySearch";
import "./styles/app.css";

function App() {
  const { activeQuery, error, isLoading, results, search } = useCitySearch();

  return (
    <main className="app-shell">
      <h1 className="app-title">City Search</h1>
      <SearchBar isLoading={isLoading} onSearch={search} />
      {isLoading ? <p className="results-message">Searching...</p> : null}
      {error ? <p className="results-message error-message">{error}</p> : null}
      {!isLoading && !error ? (
        <SearchResultsTable query={activeQuery} results={results} />
      ) : null}
    </main>
  );
}

export default App;
