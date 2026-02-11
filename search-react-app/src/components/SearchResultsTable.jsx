export function SearchResultsTable({ query, results }) {
  if (!query) {
    return (
      <p className="results-message">Enter a query and click Search to find cities.</p>
    );
  }

  if (results.length === 0) {
    return <p className="results-message">No matching cities found.</p>;
  }

  return (
    <div className="results-table-wrapper">
      <table className="results-table">
        <thead>
          <tr>
            <th>Name</th>
            <th>Country</th>
            <th>Description</th>
            <th>Population</th>
          </tr>
        </thead>
        <tbody>
          {results.map((city) => (
            <tr key={city.id}>
              <td>{city.name}</td>
              <td>{city.country}</td>
              <td>{city.description}</td>
              <td>{city.population.toLocaleString()}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
