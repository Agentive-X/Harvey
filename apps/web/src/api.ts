export type ContractSummary = {
  contract_id: string;
  title: string;
  parties: string[];
  section_count: number;
  synthetic: true;
};

export type ContractSection = {
  section_id: string;
  heading: string;
  text: string;
};

export type ContractDetail = ContractSummary & {
  sections: ContractSection[];
  limitations: string[];
};

type ErrorDetail = {
  detail?: unknown;
};

function isRecord(value: unknown): value is Record<string, unknown> {
  return typeof value === "object" && value !== null;
}

function getErrorMessage(payload: unknown, status: number): string {
  if (isRecord(payload)) {
    const detail = (payload as ErrorDetail).detail;
    if (typeof detail === "string") {
      return detail;
    }
  }
  return `Harvey request failed with HTTP ${status}.`;
}

async function requestJson<T>(path: string): Promise<T> {
  const response = await fetch(path);
  const payload: unknown = await response.json();
  if (!response.ok) {
    throw new Error(getErrorMessage(payload, response.status));
  }
  return payload as T;
}

export function getContracts(): Promise<ContractSummary[]> {
  return requestJson<ContractSummary[]>("/api/contracts");
}

export function getContract(contractId: string): Promise<ContractDetail> {
  return requestJson<ContractDetail>(`/api/contracts/${encodeURIComponent(contractId)}`);
}

export type ClauseMatch = {
  section_heading: string;
  excerpt: string;
  matched_terms: string[];
};

export type ClauseCategoryResult = {
  category_id: string;
  label: string;
  located: boolean;
  matches: ClauseMatch[];
};

export type ClauseInventory = {
  title: string;
  section_count: number;
  located_count: number;
  categories: ClauseCategoryResult[];
  limitations: string[];
};

export type ChecklistProfileId = "saas_subscription" | "professional_services" | "dpa";

export type ChecklistResult = {
  profile_id: ChecklistProfileId;
  label: string;
  items: { category_id: string; label: string; importance: "expected" | "common"; located: boolean }[];
  expected_but_missing: string[];
  reviewed_by: string | null;
  note: string;
};

export async function createClauseInventory(title: string, text: string): Promise<ClauseInventory> {
  return postClauseRequest<ClauseInventory>("/api/clause-inventory", { title, text });
}

export async function createClauseChecklist(
  title: string,
  text: string,
  profile: ChecklistProfileId,
): Promise<{ inventory: ClauseInventory; checklist: ChecklistResult }> {
  return postClauseRequest("/api/clause-checklist", { title, text, profile });
}

async function postClauseRequest<T>(path: string, body: Record<string, string>): Promise<T> {
  const response = await fetch(path, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });
  const payload: unknown = await response.json().catch(() => null);
  if (!response.ok) {
    const detail = isRecord(payload) ? payload.detail : null;
    const message = Array.isArray(detail)
      ? detail.map((item) => (isRecord(item) && typeof item.msg === "string" ? item.msg : "Invalid input.")).join(" ")
      : getErrorMessage(payload, response.status);
    throw new Error(message);
  }
  return payload as T;
}

export type ExtractedText = {
  title: string;
  file_type: "docx" | "pdf";
  text: string;
  characters: number;
  truncated: boolean;
  warnings: string[];
};

export async function extractDocumentText(file: File): Promise<ExtractedText> {
  const form = new FormData();
  form.append("file", file);
  const response = await fetch("/api/extract-text", { method: "POST", body: form });
  const payload: unknown = await response.json().catch(() => null);
  if (!response.ok) throw new Error(getErrorMessage(payload, response.status));
  return payload as ExtractedText;
}
