"""Deterministic clause inventory for commercial SaaS/services contract text.

Locates common clause categories by heading and keyword patterns and returns
the exact matching text. It does not interpret clauses, apply any
jurisdiction's law, assess risk, or give legal advice.
"""

import re
from dataclasses import dataclass

from pydantic import BaseModel, Field, field_validator

MAX_CONTRACT_CHARACTERS = 200_000
EXCERPT_CHARACTERS = 280

INVENTORY_LIMITATIONS = [
    "Clause locations come from heading and keyword patterns, not legal interpretation.",
    "A 'not located' category may still be present under different wording; check the full text.",
    "No jurisdiction's law was applied and no clause was assessed for enforceability, risk, or fairness.",
    "This is not legal advice. Have a qualified lawyer review the contract before relying on it.",
]


@dataclass(frozen=True)
class ClauseCategory:
    category_id: str
    label: str
    patterns: tuple[str, ...]


CATEGORIES: tuple[ClauseCategory, ...] = (
    ClauseCategory("term-renewal", "Term and renewal", (r"\bterm of this agreement\b", r"\binitial term\b", r"\bauto(?:matic(?:ally)?)?[- ]?renew", r"\brenewal term\b")),
    ClauseCategory("termination", "Termination", (r"\bterminat(?:e|ion)\b",)),
    ClauseCategory("fees-payment", "Fees and payment", (r"\bfees?\b", r"\binvoice", r"\bpayment terms?\b", r"\blate payment\b")),
    ClauseCategory("confidentiality", "Confidentiality", (r"\bconfidential(?:ity)?\b", r"\bnon-disclosure\b")),
    ClauseCategory("data-protection", "Data protection and privacy", (r"\bpersonal (?:data|information)\b", r"\bdata protection\b", r"\bprivacy\b", r"\bdata processing\b", r"\bsecurity incident\b")),
    ClauseCategory("liability-cap", "Limitation of liability", (r"\blimitation of liability\b", r"\bin no event shall\b", r"\baggregate liability\b", r"\bliability (?:is|shall be) limited\b", r"\bconsequential damages\b")),
    ClauseCategory("indemnification", "Indemnification", (r"\bindemnif(?:y|ies|ication)\b", r"\bhold harmless\b")),
    ClauseCategory("warranties", "Warranties and disclaimers", (r"\bwarrant(?:y|ies|s)\b", r"\bas is\b", r"\bdisclaim")),
    ClauseCategory("ip-ownership", "Intellectual property", (r"\bintellectual property\b", r"\bownership\b", r"\blicen[cs]e (?:grant|to use)\b")),
    ClauseCategory("service-levels", "Service levels", (r"\bservice level", r"\buptime\b", r"\bavailability\b", r"\bservice credits?\b")),
    ClauseCategory("governing-law", "Governing law", (r"\bgoverning law\b", r"\bgoverned by the laws? of\b")),
    ClauseCategory("disputes", "Dispute resolution", (r"\barbitrat", r"\bjurisdiction of the courts\b", r"\bexclusive jurisdiction\b", r"\bdispute resolution\b", r"\bvenue\b")),
    ClauseCategory("assignment", "Assignment", (r"\bassign(?:ment)?\b",)),
    ClauseCategory("insurance", "Insurance", (r"\binsurance\b",)),
    ClauseCategory("deliverables-acceptance", "Deliverables and acceptance", (r"\bacceptance (?:criteria|testing|period)\b", r"\bdeliverables?\b", r"\bstatement of work\b")),
    ClauseCategory("independent-contractor", "Independent contractor status", (r"\bindependent contractor\b", r"\bno (?:employment|agency|partnership) relationship\b")),
    ClauseCategory("non-solicitation", "Non-solicitation", (r"\bnon-?solicit", r"\bsolicit (?:or hire|for employment)\b")),
    ClauseCategory("processing-instructions", "Processing on instructions", (r"\bdocumented instructions\b", r"\bonly on (?:the )?(?:documented )?instructions\b", r"\bsubject matter and duration of the processing\b")),
    ClauseCategory("subprocessors", "Sub-processors", (r"\bsub-?processors?\b",)),
    ClauseCategory("data-transfers", "International data transfers", (r"\binternational transfers?\b", r"\btransfers? of personal data\b", r"\bstandard contractual clauses\b", r"\boutside the (?:eea|european economic area|united kingdom|uk)\b")),
    ClauseCategory("breach-notification", "Breach notification", (r"\b(?:personal data|security) breach\b", r"\bwithout undue delay\b")),
    ClauseCategory("audit-rights", "Audit rights", (r"\baudits?\b", r"\binspections?\b")),
    ClauseCategory("data-return-deletion", "Return or deletion of data", (r"\breturn or delet", r"\bdelet(?:e|ion) (?:of )?(?:all )?(?:the )?(?:customer |personal )?data\b")),
)

HEADING_PATTERN = re.compile(
    r"^\s*(?:(?:section|article|clause)\s+)?(?:\d+(?:\.\d+)*\.?|[A-Z]\.|[IVXLC]+\.)\s+\S.{0,100}$"
    r"|^\s*[A-Z][A-Z0-9 ,&/'-]{3,80}$",
    re.IGNORECASE,
)


class ClauseInventoryRequest(BaseModel):
    title: str = Field(default="Pasted contract", max_length=200)
    text: str = Field(min_length=40, max_length=MAX_CONTRACT_CHARACTERS)

    @field_validator("text")
    @classmethod
    def validate_text(cls, value: str) -> str:
        if "\x00" in value:
            raise ValueError("Only plain text can be inventoried.")
        if len(value.strip()) < 40:
            raise ValueError("Paste at least 40 characters of contract text.")
        return value


class ClauseMatch(BaseModel):
    section_heading: str
    excerpt: str
    matched_terms: list[str]


class ClauseCategoryResult(BaseModel):
    category_id: str
    label: str
    located: bool
    matches: list[ClauseMatch]


class ClauseInventory(BaseModel):
    title: str
    section_count: int
    located_count: int
    categories: list[ClauseCategoryResult]
    limitations: list[str]


def split_sections(text: str) -> list[tuple[str, str]]:
    sections: list[tuple[str, list[str]]] = []
    heading, body = "Preamble", []
    for line in text.splitlines():
        stripped = line.strip()
        is_heading = bool(stripped) and len(stripped) <= 110 and HEADING_PATTERN.match(stripped)
        if is_heading and not stripped.endswith((",", ";")):
            if body or heading != "Preamble":
                sections.append((heading, body))
            heading, body = stripped, []
        elif stripped:
            body.append(stripped)
    sections.append((heading, body))
    return [(h, " ".join(b)) for h, b in sections if h != "Preamble" or b]


def _excerpt(text: str, start: int) -> str:
    begin = max(0, start - EXCERPT_CHARACTERS // 3)
    snippet = text[begin : begin + EXCERPT_CHARACTERS]
    prefix = "…" if begin > 0 else ""
    suffix = "…" if begin + EXCERPT_CHARACTERS < len(text) else ""
    return f"{prefix}{snippet}{suffix}"


def build_inventory(title: str, text: str) -> ClauseInventory:
    sections = split_sections(text)
    results: list[ClauseCategoryResult] = []
    for category in CATEGORIES:
        compiled = [re.compile(p, re.IGNORECASE) for p in category.patterns]
        matches: list[ClauseMatch] = []
        for heading, body in sections:
            searchable = f"{heading} {body}"
            found = [m for pattern in compiled if (m := pattern.search(searchable))]
            if not found:
                continue
            heading_hit = any(m.start() < len(heading) for m in found)
            first = min(found, key=lambda m: m.start())
            matches.append(
                ClauseMatch(
                    section_heading=heading,
                    excerpt=_excerpt(searchable, first.start()),
                    matched_terms=sorted({m.group(0).lower() for m in found}),
                )
            )
            if heading_hit:
                matches.insert(0, matches.pop())
        results.append(
            ClauseCategoryResult(
                category_id=category.category_id,
                label=category.label,
                located=bool(matches),
                matches=matches[:3],
            )
        )
    return ClauseInventory(
        title=title,
        section_count=len(sections),
        located_count=sum(result.located for result in results),
        categories=results,
        limitations=INVENTORY_LIMITATIONS,
    )
