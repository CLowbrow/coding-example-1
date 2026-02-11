export function LoadMoreButton({ disabled, onClick }) {
  return (
    <button className="load-more-button" type="button" onClick={onClick} disabled={disabled}>
      {disabled ? "Loading..." : "Load more"}
    </button>
  );
}
