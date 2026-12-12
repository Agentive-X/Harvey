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

export async function createClauseInventory(title: string, text: string): Promise<ClauseInventory> {
  const response = await fetch("/api/clause-inventory", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title, text }),
  });
  const payload: unknown = await response.json().catch(() => null);
  if (!response.ok) {
    const detail = isRecord(payload) ? payload.detail : null;
    const message = Array.isArray(detail)
      ? detail.map((item) => (isRecord(item) && typeof item.msg === "string" ? item.msg : "Invalid input.")).join(" ")
      : getErrorMessage(payload, response.status);
    throw new Error(message);
  }
  return payload as ClauseInventory;
}
