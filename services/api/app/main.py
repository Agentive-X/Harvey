from fastapi import FastAPI, HTTPException

from .fixtures import get_contract, list_contracts
from .schemas import ContractDetail, ContractSummary

app = FastAPI(
    title="Harvey Synthetic Contract Text Explorer",
    version="0.1.0",
    description="Local-only API for fixed synthetic document section samples.",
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
