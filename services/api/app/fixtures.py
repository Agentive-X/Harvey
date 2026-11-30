from dataclasses import dataclass

from .schemas import ContractDetail, ContractSection, ContractSummary


@dataclass(frozen=True)
class SectionFixture:
    section_id: str
    heading: str
    text: str


@dataclass(frozen=True)
class ContractFixture:
    contract_id: str
    title: str
    parties: tuple[str, ...]
    sections: tuple[SectionFixture, ...]


SYNTHETIC_CONTRACTS: tuple[ContractFixture, ...] = (
    ContractFixture(
        contract_id="sample-saas",
        title="Synthetic SaaS subscription sample",
        parties=("Example Provider", "Example Customer"),
        sections=(
            SectionFixture(
                section_id="service",
                heading="Service description",
                text=(
                    "This fictional sample describes a hosted workspace for "
                    "demonstration records. No service is provided."
                ),
            ),
            SectionFixture(
                section_id="term",
                heading="Sample period",
                text=(
                    "For interface testing only, this sample displays a "
                    "one-month period. It creates no subscription."
                ),
            ),
            SectionFixture(
                section_id="fees",
                heading="Sample fees",
                text=(
                    "The fictional order form refers to a sample fee schedule. "
                    "No amount is due or charged."
                ),
            ),
            SectionFixture(
                section_id="data",
                heading="Sample data",
                text=(
                    "Only invented project records appear in this example. "
                    "No real personal or confidential customer data is included."
                ),
            ),
            SectionFixture(
                section_id="support",
                heading="Sample support",
                text=(
                    "The fictional sample mentions support by email. "
                    "No support service or email channel is connected."
                ),
            ),
        ),
    ),
    ContractFixture(
        contract_id="sample-services",
        title="Synthetic professional services sample",
        parties=("Example Consultant", "Example Customer"),
        sections=(
            SectionFixture(
                section_id="services",
                heading="Sample services",
                text=(
                    "This fictional example describes preparation of a "
                    "demonstration project summary. No consulting service is provided."
                ),
            ),
            SectionFixture(
                section_id="deliverables",
                heading="Sample deliverables",
                text=(
                    "The fictional project summary is listed as a sample "
                    "deliverable. No work product is created."
                ),
            ),
            SectionFixture(
                section_id="schedule",
                heading="Sample schedule",
                text=(
                    "The example refers to a demonstration schedule with no "
                    "real dates or service commitments."
                ),
            ),
            SectionFixture(
                section_id="expenses",
                heading="Sample expenses",
                text=(
                    "This sample contains no reimbursable expenses and "
                    "does not authorize any payment."
                ),
            ),
        ),
    ),
)

LIMITATIONS = [
    "These fixtures are invented interface samples, not legal documents.",
    "No legal interpretation, advice, citation, or attorney review is performed.",
    "No uploads, external source requests, models, or persistent storage are used.",
]


def list_contracts() -> list[ContractSummary]:
    return [
        ContractSummary(
            contract_id=fixture.contract_id,
            title=fixture.title,
            parties=list(fixture.parties),
            section_count=len(fixture.sections),
            synthetic=True,
        )
        for fixture in SYNTHETIC_CONTRACTS
    ]


def get_contract(contract_id: str) -> ContractDetail | None:
    fixture = next(
        (item for item in SYNTHETIC_CONTRACTS if item.contract_id == contract_id),
        None,
    )
    if fixture is None:
        return None

    sections = [
        ContractSection(
            section_id=section.section_id,
            heading=section.heading,
            text=section.text,
        )
        for section in fixture.sections
    ]
    return ContractDetail(
        contract_id=fixture.contract_id,
        title=fixture.title,
        parties=list(fixture.parties),
        section_count=len(sections),
        synthetic=True,
        sections=sections,
        limitations=LIMITATIONS,
    )
