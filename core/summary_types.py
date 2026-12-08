"""The nine summary types and the heading template the model must follow for each."""
from __future__ import annotations

from enum import Enum


class SummaryType(str, Enum):
    NARRATIVE_DEPOSITION = "narrative_deposition"
    PAGE_LINE_DEPOSITION = "page_line_deposition"
    TRIAL = "trial"
    TRIAL_DAILIES = "trial_dailies"
    ARBITRATION = "arbitration"
    PERSONAL_INJURY_DEPOSITION = "personal_injury_deposition"
    MEDICAL_CHRONOLOGY = "medical_chronology"
    MEDICAL_NARRATIVE = "medical_narrative"
    HEARING = "hearing"

    @property
    def label(self) -> str:
        return _LABELS[self]

    @property
    def template(self) -> str:
        return _TEMPLATES[self]


_LABELS: dict[SummaryType, str] = {
    SummaryType.NARRATIVE_DEPOSITION: "Narrative Deposition Summary",
    SummaryType.PAGE_LINE_DEPOSITION: "Page-Line Deposition Summary",
    SummaryType.TRIAL: "Trial Summary",
    SummaryType.TRIAL_DAILIES: "Trial Dailies Summary",
    SummaryType.ARBITRATION: "Arbitration Summary",
    SummaryType.PERSONAL_INJURY_DEPOSITION: "Personal Injury Deposition Summary",
    SummaryType.MEDICAL_CHRONOLOGY: "Medical Chronology Summary",
    SummaryType.MEDICAL_NARRATIVE: "Medical Narrative Summary",
    SummaryType.HEARING: "Hearing Summary",
}

_TEMPLATES: dict[SummaryType, str] = {
    SummaryType.NARRATIVE_DEPOSITION: """\
## Case Information
- **Case Name & Number:**
- **Date Filed:**
- **Jurisdiction:**
- **Type of Proceeding:**
- **Court:**
- **Date of Judgment:**

## Parties and Representation
- **Complainant:**
- **Defendants:**
- **Counsel for Complainant:**
- **Counsel for Defendant:**

## Procedural History and Timeline of Key Events
## Key Documents, Evidence, and Exhibits
## Points of Interest
## Applicable Laws and Precedents
## Background and Case Details
## Legal Arguments
## Court's Analysis and Findings
## Decision and Orders
## Significance of the Judgment
""",
    SummaryType.PAGE_LINE_DEPOSITION: """\
## Deposition Information
- **Case Name & Number:**
- **Deponent:**
- **Date and Location of Deposition:**
- **Examining Attorney(s):**
- **Defending Attorney(s):**

## Page-Line Summary
A markdown table with the columns | Page:Line | Topic | Summary of Testimony |.
Use one row per distinct topic, in transcript order. Cite page:line ranges
(e.g. 12:4–13:9) when line numbers appear in the text; otherwise cite the page.

## Objections and Instructions Not to Answer
## Exhibits Referenced
## Key Admissions and Inconsistencies
""",
    SummaryType.TRIAL: """\
## Case Information
- **Case Name and Number:**
- **Jurisdiction:**
- **Judge:**

## Parties and Representation
- **Plaintiff(s):**
- **Defendant(s):**
- **Counsel for Plaintiff(s):**
- **Counsel for Defendant(s):**

## Pre-Trial Motions and Rulings
## Opening Statements
## Witnesses and Testimonies
## Evidence Presented
## Key Legal Arguments
## Closing Arguments
## Jury Instructions (if applicable)
## Verdict
## Post-Trial Motions
## Appeal (if applicable)
## Conclusion
""",
    SummaryType.TRIAL_DAILIES: """\
## Trial Day Information
- **Case Name and Number:**
- **Trial Day / Date:**
- **Judge:**
- **Counsel Present:**

## Proceedings Outside the Presence of the Jury
## Witnesses Called (in order)
For each witness: name, who called them, and the key points of the direct,
cross, and redirect examination, with page references.

## Exhibits Offered, Admitted, or Excluded
## Objections and Rulings
## Motions Made and Rulings
## Notable Moments and Admissions
## Scheduling and Next Day Outlook
""",
    SummaryType.ARBITRATION: """\
## Arbitration Information
- **Case / Reference Number:**
- **Arbitral Institution and Rules:**
- **Arbitrator(s) / Tribunal:**
- **Seat and Governing Law:**
- **Date(s) of Hearing and Award:**

## Parties and Representation
- **Claimant(s) and Counsel:**
- **Respondent(s) and Counsel:**

## Arbitration Agreement and Jurisdiction
## Background of the Dispute
## Claims and Relief Sought
## Defences and Counterclaims
## Evidence and Witnesses
## Tribunal's Analysis and Findings
## Award (amounts, interest, costs)
## Dissent or Separate Opinions (if any)
## Enforcement or Challenge Considerations
""",
    SummaryType.PERSONAL_INJURY_DEPOSITION: """\
## Deposition Information
- **Case Name & Number:**
- **Deponent and Role (plaintiff, defendant, witness, expert):**
- **Date of Deposition:**
- **Attorneys Present:**

## Deponent Background (education, employment, prior claims or injuries)
## Incident Description (date, location, sequence of events)
## Liability Facts
## Injuries Claimed
## Medical Treatment Received
## Impact on Work and Daily Life (lost wages, limitations)
## Damages Claimed
## Prior and Subsequent Accidents or Injuries
## Key Admissions, Inconsistencies, and Credibility Issues
## Exhibits Referenced
""",
    SummaryType.MEDICAL_CHRONOLOGY: """\
## Patient Information
- **Patient Name:**
- **Date of Incident/Injury:**
- **Primary Complaint or Diagnosis:**

## Timeline of Medical Events
A markdown table with the columns
| Date | Provider/Facility | Findings/Examinations | Treatments/Medications | Page |,
one row per encounter in date order. Include significant changes in condition,
relevant lab results or imaging, and surgical procedures.

## Ongoing or Future Care
## Prognosis
## Gaps in Treatment
## Summary of Key Medical Findings
""",
    SummaryType.MEDICAL_NARRATIVE: """\
## Patient Information
- **Patient Name:**
- **Date of Incident/Injury:**
- **Treating Providers:**

## Pre-Incident Medical History
## Mechanism of Injury
## Initial Presentation and Emergency Care
## Course of Treatment (written as a narrative, in date order)
## Diagnostic Findings
## Current Condition and Prognosis
## Causation Opinions Stated by Providers
## Future Medical Needs and Estimated Costs
## Conclusion
""",
    SummaryType.HEARING: """\
## Hearing Information
- **Case Name and Number:**
- **Court / Tribunal:**
- **Presiding Judge or Officer:**
- **Date of Hearing:**
- **Type of Hearing:**

## Parties and Counsel Present
## Matters Before the Court
## Arguments by Each Party
## Evidence or Testimony Presented
## Questions and Observations from the Bench
## Rulings and Orders
## Next Steps and Next Hearing Date
""",
}
