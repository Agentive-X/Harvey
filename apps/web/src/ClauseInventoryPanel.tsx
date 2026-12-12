import { useState, type ChangeEvent, type FormEvent } from "react";
import {
  createClauseChecklist,
  createClauseInventory,
  extractDocumentText,
  type ChecklistProfileId,
  type ChecklistResult,
  type ClauseInventory,
} from "./api";

const PROFILES: { id: ChecklistProfileId; label: string }[] = [
  { id: "saas_subscription", label: "SaaS subscription agreement" },
  { id: "professional_services", label: "Professional services agreement" },
  { id: "dpa", label: "Data processing agreement (DPA)" },
];

export function ClauseInventoryPanel() {
  const [title, setTitle] = useState("");
  const [text, setText] = useState("");
  const [profile, setProfile] = useState<ChecklistProfileId | "">("");
  const [inventory, setInventory] = useState<ClauseInventory | null>(null);
  const [checklist, setChecklist] = useState<ChecklistResult | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const [uploadNotes, setUploadNotes] = useState<string[]>([]);

  const loadDocument = async (event: ChangeEvent<HTMLInputElement>) => {
    const file = event.target.files?.[0];
    event.target.value = "";
    if (!file) return;
    setError(null);
    setUploadNotes([]);
    setLoading(true);
    try {
      const extracted = await extractDocumentText(file);
      setTitle(extracted.title);
      setText(extracted.text);
      setUploadNotes([`Extracted ${extracted.characters.toLocaleString()} characters from the ${extracted.file_type.toUpperCase()}.`, ...extracted.warnings]);
    } catch (uploadError) {
      setError(uploadError instanceof Error ? uploadError.message : "The file could not be read.");
    } finally {
      setLoading(false);
    }
  };

  const submit = async (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError(null);
    setInventory(null);
    setChecklist(null);
    setLoading(true);
    const name = title.trim() || "Pasted contract";
    try {
      if (profile) {
        const result = await createClauseChecklist(name, text, profile);
        setInventory(result.inventory);
        setChecklist(result.checklist);
      } else {
        setInventory(await createClauseInventory(name, text));
      }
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
        <label className="field-label" htmlFor="inventory-file">Upload .docx or .pdf (read locally, not stored)</label>
        <input
          id="inventory-file"
          type="file"
          accept=".docx,.pdf,application/pdf,application/vnd.openxmlformats-officedocument.wordprocessingml.document"
          onChange={(e) => void loadDocument(e)}
          disabled={loading}
        />
        {uploadNotes.length > 0 && <ul className="help-text">{uploadNotes.map((n) => <li key={n}>{n}</li>)}</ul>}
        <label className="field-label" htmlFor="inventory-name">Document name (optional)</label>
        <input id="inventory-name" value={title} maxLength={200} onChange={(e) => setTitle(e.target.value)} disabled={loading} />
        <label className="field-label" htmlFor="inventory-profile">Contract type checklist (optional)</label>
        <select
          id="inventory-profile"
          value={profile}
          onChange={(e) => setProfile(e.target.value as ChecklistProfileId | "")}
          disabled={loading}
        >
          <option value="">No checklist</option>
          {PROFILES.map((p) => <option key={p.id} value={p.id}>{p.label}</option>)}
        </select>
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

      {checklist && (
        <div aria-live="polite">
          <p className="eyebrow">{checklist.label.toUpperCase()} CHECKLIST · DRAFT</p>
          <p className="document-note">
            {checklist.expected_but_missing.length === 0
              ? "Every expected clause type was located."
              : `Expected but not located: ${checklist.expected_but_missing.join(", ")}.`}
          </p>
          <ul className="inventory-list">
            {checklist.items.map((item) => (
              <li key={item.category_id}>
                {item.label} <span className="help-text">({item.importance})</span>{" "}
                <span className={item.located ? "verbatim-tag" : "sample-badge"}>{item.located ? "LOCATED" : "NOT LOCATED"}</span>
              </li>
            ))}
          </ul>
          <p className="help-text">{checklist.note}</p>
        </div>
      )}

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
