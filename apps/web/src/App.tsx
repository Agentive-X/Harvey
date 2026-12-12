import { useEffect, useState } from "react";
import { ClauseInventoryPanel } from "./ClauseInventoryPanel";
import {
  getContract,
  getContracts,
  type ContractDetail,
  type ContractSummary,
} from "./api";

export function App() {
  const [contracts, setContracts] = useState<ContractSummary[]>([]);
  const [selectedContractId, setSelectedContractId] = useState("");
  const [selectedSectionId, setSelectedSectionId] = useState("");
  const [contract, setContract] = useState<ContractDetail | null>(null);
  const [loadError, setLoadError] = useState<string | null>(null);
  const [contractError, setContractError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);
  const selectedSection =
    contract?.sections.find((item) => item.section_id === selectedSectionId) ?? null;

  useEffect(() => {
    let active = true;
    getContracts()
      .then((items) => {
        if (!active) return;
        setContracts(items);
        setSelectedContractId(items[0]?.contract_id ?? "");
        setLoadError(items.length ? null : "No synthetic sample documents are available.");
      })
      .catch((cause: unknown) => {
        if (active) {
          setLoadError(
            cause instanceof Error ? cause.message : "Could not load synthetic samples.",
          );
        }
      });
    return () => {
      active = false;
    };
  }, []);

  useEffect(() => {
    if (!selectedContractId) {
      setContract(null);
      setSelectedSectionId("");
      return;
    }

    let active = true;
    setLoading(true);
    setContractError(null);
    setContract(null);

    getContract(selectedContractId)
      .then((result) => {
        if (!active) return;
        setContract(result);
        setSelectedSectionId(result.sections[0]?.section_id ?? "");
      })
      .catch((cause: unknown) => {
        if (active) {
          setContractError(
            cause instanceof Error ? cause.message : "Could not load the selected sample.",
          );
        }
      })
      .finally(() => {
        if (active) setLoading(false);
      });

    return () => {
      active = false;
    };
  }, [selectedContractId]);

  return (
    <main className="page-shell">
      <header className="topbar">
        <a className="brand" href="/" aria-label="Harvey home">
          <span className="brand-mark" aria-hidden="true">H</span>
          <span>Harvey</span>
        </a>
        <span className="environment-tag">LOCAL SYNTHETIC DEMO</span>
      </header>

      <section className="intro">
        <p className="eyebrow">PHASE 1 · SAMPLE TEXT ONLY</p>
        <h1>Browse contract text.<br /><span>No legal conclusions are generated.</span></h1>
        <p className="intro-copy">
          Explore fixed, fictional commercial-services samples by section. This
          prototype does not review meaning, apply law, or process real documents.
        </p>
      </section>

      <div className="safety-banner" role="note">
        <strong>Not legal advice. No attorney review is performed.</strong>
        <span>Only built-in synthetic text is shown; nothing is uploaded, saved, or sent.</span>
      </div>

      <div className="layout">
        <section className="sample-card" aria-labelledby="sample-title">
          <div className="card-heading">
            <div>
              <p className="eyebrow">SYNTHETIC DOCUMENT EXPLORER</p>
              <h2 id="sample-title">Choose a sample</h2>
            </div>
            <span className="sample-badge">NOT A LEGAL DOCUMENT</span>
          </div>

          {loadError ? (
            <p className="error-text" role="alert">{loadError}</p>
          ) : (
            <>
              <label className="field-label" htmlFor="contract">Sample document</label>
              <select
                id="contract"
                value={selectedContractId}
                onChange={(event) => {
                  setSelectedContractId(event.currentTarget.value);
                  setSelectedSectionId("");
                }}
                disabled={loading || contracts.length === 0}
              >
                {contracts.map((item) => (
                  <option key={item.contract_id} value={item.contract_id}>
                    {item.title}
                  </option>
                ))}
              </select>

              {contract && (
                <>
                  <p className="parties">
                    Synthetic parties: {contract.parties.join(" and ")}
                  </p>
                  <label className="field-label" htmlFor="section">Text section</label>
                  <select
                    id="section"
                    value={selectedSectionId}
                    onChange={(event) => setSelectedSectionId(event.currentTarget.value)}
                    disabled={loading || contract.sections.length === 0}
                  >
                    {contract.sections.map((section) => (
                      <option key={section.section_id} value={section.section_id}>
                        {section.heading}
                      </option>
                    ))}
                  </select>
                </>
              )}
            </>
          )}
          {contractError && <p className="error-text" role="alert">{contractError}</p>}
        </section>

        <aside className="boundary-card">
          <p className="eyebrow">PHASE 1 BOUNDARY</p>
          <h2>Inventory, not analysis</h2>
          <ul>
            <li>Only fixed, synthetic sample documents are available.</li>
            <li>Section headings and text are displayed verbatim from local fixtures.</li>
            <li>No uploads, legal interpretation, citations, risk scores, or redlines.</li>
            <li>No model, external source, database, or persistence is connected.</li>
          </ul>
          <div className="sample-count">
            <strong>{contracts.length || "—"}</strong>
            <span>synthetic sample documents</span>
          </div>
        </aside>
      </div>

      <section className="document-card" aria-live="polite">
        {loading ? (
          <p className="help-text">Loading the selected synthetic sample...</p>
        ) : selectedSection ? (
          <>
            <div className="document-heading">
              <div>
                <p className="eyebrow">SYNTHETIC TEXT · NOT REVIEWED</p>
                <h2>{selectedSection.heading}</h2>
              </div>
              <span className="verbatim-tag">SAMPLE TEXT</span>
            </div>
            <blockquote>{selectedSection.text}</blockquote>
            <p className="document-note">
              This invented text is for interface testing only. It is not a real
              agreement and has not been evaluated for legal meaning.
            </p>
          </>
        ) : contractError ? (
          <p className="help-text">The selected sample could not be displayed.</p>
        ) : (
          <p className="help-text">Select a sample document to browse its text.</p>
        )}
      </section>

      <details className="limitations">
        <summary>Prototype limitations</summary>
        <ul>
          {contract?.limitations.map((limitation) => <li key={limitation}>{limitation}</li>) ?? (
            <>
              <li>Samples are fictional and not legal documents.</li>
              <li>No legal analysis, advice, or attorney review is performed.</li>
              <li>No uploads, external calls, or persistent storage are supported.</li>
            </>
          )}
        </ul>
      </details>

      <footer>
        <span>Harvey Phase 1 · Local synthetic section inventory</span>
        <span>Do not use this prototype to review a real contract.</span>
      </footer>
      <ClauseInventoryPanel />
    </main>
  );
}
