from fastapi import FastAPI, HTTPException

from .clauses import ClauseInventory, ClauseInventoryRequest, build_inventory
from .fixtures import get_contract, list_contracts
from .schemas import ContractDetail, ContractSummary

app = FastAPI(
    title="Harvey Synthetic Contract Text Explorer",
    version="0.2.0",
    description="Local-only API for synthetic contract samples and pattern-based clause inventories.",
)


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/api/contracts", response_model=list[ContractSummary])
def get_contract_list() -> list[ContractSummary]:
    return list_contracts()


@app.get("/api/contracts/{contract_id}", response_model=ContractDetail)
def get_contract_detail(contract_id: str) -> ContractDetail:
    contract = get_contract(contract_id)
    if contract is None:
        raise HTTPException(status_code=404, detail="Synthetic sample not found.")
    return contract


@app.post("/api/clause-inventory", response_model=ClauseInventory)
def create_clause_inventory(request: ClauseInventoryRequest) -> ClauseInventory:
    return build_inventory(request.title, request.text)


@app.get("/api/contracts/{contract_id}/clause-inventory", response_model=ClauseInventory)
def get_contract_clause_inventory(contract_id: str) -> ClauseInventory:
    contract = get_contract(contract_id)
    if contract is None:
        raise HTTPException(status_code=404, detail="Synthetic sample not found.")
    text = "\n".join(f"{section.heading}\n{section.text}" for section in contract.sections)
    return build_inventory(contract.title, text)
