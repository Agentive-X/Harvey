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
