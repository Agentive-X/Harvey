from typing import Literal

from pydantic import BaseModel


class ContractSummary(BaseModel):
    contract_id: str
    title: str
    parties: list[str]
    section_count: int
    synthetic: Literal[True]


class ContractSection(BaseModel):
    section_id: str
    heading: str
    text: str


class ContractDetail(ContractSummary):
    sections: list[ContractSection]
    limitations: list[str]
