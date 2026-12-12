import { useState, type FormEvent } from "react";
import { createClauseInventory, type ClauseInventory } from "./api";

export function ClauseInventoryPanel() {
  const [title, setTitle] = useState("");
  const [text, setText] = useState("");
  const [inventory, setInventory] = useState<ClauseInventory | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const submit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError(null);
    setInventory(null);
    setLoading(true);
    try {
      setInventory(await createClauseInventory(title.trim() || "Pasted contract", text));
    } catch (requestError) {
      setError(requestError instanceof Error ? requestError.message : "The clause inventory request failed.");
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="document-card" aria-labelledby="inventory-title">
      <p className="eyebrow">CLAUSE INVENTORY · PATTERN MATCHING ONLY</p>
      <h2 id="inventory-title">Locate common clauses in contract text</h2>
      <p className="help-text">
        Paste the text of a commercial SaaS or services contract. Harvey lists where common clause
        types appear, quoting the text it matched, and which ones it could not locate. It does not
        interpret clauses, apply any law, or give legal advice. Use synthetic or non-confidential text.
      </p>
      <form onSubmit={submit}>
        <label className="field-label" htmlFor="inventory-name">Document name (optional)</label>
        <input id="inventory-name" value={title} maxLength={200} onChange={(e) => setTitle(e.target.value)} disabled={loading} />
        <label className="field-label" htmlFor="inventory-text">Contract text</label>
        <textarea
          id="inventory-text"
          rows={10}
          value={text}
          maxLength={200_000}
          onChange={(e) => setText(e.target.value)}
          disabled={loading}
        />
        {error && <p className="error-text" role="alert">{error}</p>}
        <button type="submit" disabled={loading || text.trim().length < 40}>
          {loading ? "Locating clauses…" : "Build clause inventory"}
        </button>
      </form>

      {inventory && (
        <div aria-live="polite">
          <p className="document-note">
            {inventory.located_count} of {inventory.categories.length} clause types located across{" "}
            {inventory.section_count} sections.
          </p>
          <ul className="inventory-list">
            {inventory.categories.map((category) => (
              <li key={category.category_id}>
                <strong>{category.label}</strong>{" "}
                <span className={category.located ? "verbatim-tag" : "sample-badge"}>
                  {category.located ? "LOCATED" : "NOT LOCATED · CHECK MANUALLY"}
                </span>
                {category.matches.map((match) => (
                  <blockquote key={`${category.category_id}-${match.section_heading}`}>
                    <cite>{match.section_heading}</cite>
                    <p>{match.excerpt}</p>
                  </blockquote>
                ))}
              </li>
            ))}
          </ul>
          <ul className="help-text">
            {inventory.limitations.map((limitation) => <li key={limitation}>{limitation}</li>)}
          </ul>
        </div>
      )}
    </section>
  );
}
