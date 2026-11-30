# Curriculum source review — 3 November 2026

The user's approved research sources are resources in `Papers.xlsx`, Harvard
C-CHANGE specifically, and other material with a verified Creative Commons
license that permits adaptation. A general Harvard affiliation or free online
access does not establish eligibility.

The published catalog still contains 65 lessons: **40 spreadsheet-based,
24 Harvard C-CHANGE-based, and one retained under CC BY 4.0**. The accompanying
`curriculum-source-audit.csv` records each primary source, its approval basis,
spreadsheet rows where applicable, and license evidence for the exception.
Spreadsheet row identities were checked against the workbook. Earlier DOI/title
alias matches are retained from `IRISTEM_Papers_Translation_Audit.csv`.

## Changes

- Replaced *Connecting Environments to Human Health* (general Harvard Chan
  environment topic page plus Harvard news) with *Plants and Climate: Testing
  the Promise of Carbon Removal*, from Sheet1 row 110. Read the full article at
  [PMC](https://pmc.ncbi.nlm.nih.gov/articles/PMC12651577/).
- Replaced *Investigating Climate Health: New Research on Air Pollution and
  Extreme Heat* (general Harvard Chan news) with *Designing for Informed Consent:
  Lessons from Browser Privacy*, from Sheet1 row 102. Read the original
  [Mozilla paper](https://old.vsdesign.org/publications/pdf/friedman_consent_mozilla.pdf).
  Removed the two retired PDFs and HTML pages from `main`, Netlify's publish
  directory. Their originals remain recoverable through git.
- Removed the Salata Institute reference and its attributed claim from the
  medical-professional training lesson. Its remaining research sources are
  C-CHANGE pages.
- Removed the Harvard Crimson reference, quotations, numerical claims, training
  details, and associated infographic material from the climate-creators lesson.
  Revised the affected sections using the approved C-CHANGE program page. The
  lesson now distinguishes program goals from measured audience outcomes.
- Retained the Philadelphia flood lesson because the original paper explicitly
  permits adaptation under **CC BY 4.0**. Added its missing catalog DOI link and a
  PDF attribution/license page documenting adaptation and figure credit.
  [Publisher's rights statement](https://www.nature.com/articles/s44304-026-00186-8#rightslink).
- Preserved the preceding correction to the plastics lesson: full citation,
  source DOI link, and original-author attribution. Spreadsheet row 107 remains
  in the internal audit only.

The PLOS paper cited alongside the C-CHANGE medical-curriculum article is also
explicitly CC BY, as stated in its
[copyright notice](https://journals.plos.org/climate/article?id=10.1371/journal.pclm.0000727).
Other papers mentioned in approved articles remain attributed as research
*described in those articles*, rather than being claimed as independently read
or newly approved sources.

## Verification and limits

The page builder now rejects a missing approval, changed primary source URL,
general Harvard URL classified as C-CHANGE, or a CC exception lacking recorded
license evidence. This is an editorial provenance check, not an automated
scientific fact-check or an independent license audit of every historical image.

New lessons distinguish source findings from original classroom exercises.
Their PDFs are reproducible from `lesson-replacements.json` and
`build_replacement_lessons.py`. Page layouts, source links, PDF metadata counts,
catalog membership, and removal of the retired published files were checked.
No live-site deployment was performed as part of this local revision.

The October research inventory and adaptation backlog are historical snapshots;
rows 102 and 110 now have local adaptations created by this revision.

## Citation and layout follow-up

Public replacement lessons cite the original publications with author names,
year, title, and a DOI or original paper link. Spreadsheet references were
removed from PDF footers, adaptation notes, and metadata. The plastics reference
page likewise cites the original review and its CC BY license. Internal numeric
lesson/page codes (such as `12 / 05`) and numbered section labels were removed
from the PDF library; these were layout identifiers, not dates. The climate
creators source is identified as a program webpage, not a research paper.
