"""Clause checklist profiles per contract type.

A profile lists the clause categories a reviewer would normally expect in that
kind of contract. The profiles are drafts written from common practice and have
not been reviewed by a lawyer; every result says so until `reviewed_by` is set.
"""

from dataclasses import dataclass
from typing import Literal

from pydantic import BaseModel

from .clauses import ClauseInventory

ProfileId = Literal["saas_subscription", "professional_services", "dpa"]


@dataclass(frozen=True)
class ChecklistProfile:
    profile_id: ProfileId
    label: str
    expected: tuple[str, ...]
    common: tuple[str, ...]
    reviewed_by: str | None = None


PROFILES: dict[str, ChecklistProfile] = {
    p.profile_id: p
    for p in (
        ChecklistProfile(
            "saas_subscription",
            "SaaS subscription agreement",
            expected=("term-renewal", "termination", "fees-payment", "confidentiality", "data-protection",
                      "liability-cap", "indemnification", "warranties", "ip-ownership", "service-levels",
                      "governing-law"),
            common=("disputes", "assignment", "insurance"),
        ),
        ChecklistProfile(
            "professional_services",
            "Professional services agreement",
            expected=("term-renewal", "termination", "fees-payment", "deliverables-acceptance", "ip-ownership",
                      "confidentiality", "liability-cap", "indemnification", "warranties",
                      "independent-contractor", "governing-law"),
            common=("insurance", "non-solicitation", "disputes", "assignment"),
        ),
        ChecklistProfile(
            "dpa",
            "Data processing agreement (DPA)",
            expected=("processing-instructions", "confidentiality", "data-protection", "subprocessors",
                      "data-transfers", "breach-notification", "audit-rights", "data-return-deletion"),
            common=("liability-cap", "governing-law", "term-renewal"),
        ),
    )
}

UNREVIEWED_NOTE = (
    "This checklist is a draft based on common practice and has not been reviewed by a lawyer. "
    "A missing item means Harvey's patterns did not locate it, not that the contract is deficient."
)


class ChecklistItem(BaseModel):
    category_id: str
    label: str
    importance: Literal["expected", "common"]
    located: bool


class ChecklistResult(BaseModel):
    profile_id: ProfileId
    label: str
    items: list[ChecklistItem]
    expected_but_missing: list[str]
    reviewed_by: str | None
    note: str


def apply_checklist(inventory: ClauseInventory, profile_id: ProfileId) -> ChecklistResult:
    profile = PROFILES[profile_id]
    by_id = {c.category_id: c for c in inventory.categories}
    items = [
        ChecklistItem(category_id=cid, label=by_id[cid].label, importance=importance, located=by_id[cid].located)
        for importance, ids in (("expected", profile.expected), ("common", profile.common))
        for cid in ids
    ]
    note = UNREVIEWED_NOTE if profile.reviewed_by is None else f"Checklist reviewed by {profile.reviewed_by}."
    return ChecklistResult(
        profile_id=profile.profile_id,
        label=profile.label,
        items=items,
        expected_but_missing=[i.label for i in items if i.importance == "expected" and not i.located],
        reviewed_by=profile.reviewed_by,
        note=note,
    )
