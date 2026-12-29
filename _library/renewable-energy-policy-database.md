---
layout: library-item
title: Renewable Energy Policy Database
date: '2026-10-01'
entry_type: Dataset
year: '2026'
bibtex_key: REN21PolicyDatabase
is_event: false
description: The REN21 Policy Database is a comprehensive resource providing information
  on renewable energy policies and regulatory frameworks worldwide.
standfirst: The REN21 Policy Database is a comprehensive resource providing information
  on renewable energy policies and regulatory frameworks worldwide.
abstract: The REN21 Policy Database is a comprehensive resource providing information
  on renewable energy policies and regulatory frameworks worldwide. It enables users
  to explore and compare national and subnational policies, strategies, and measures
  designed to support renewable energy deployment and accelerate the global energy
  transition. By bringing together policy information from different countries and
  regions, the database supports policymakers, researchers, industry stakeholders,
  and other users in understanding policy developments, identifying trends, and informing
  evidence-based decision-making for a sustainable energy future.
categories:
- other
authors:
- REN21
role: co-author
preview: 2026_renewable_energy_policy_database
xlsx: 2026_ren21_policy_database.xlsx, 2026_ren21_database_taxonomy_with_description.xlsx
readme: 2026_ren21_policy_database_readme.md
url: https://zenodo.org/records/23693922
doi: https://doi.org/10.5281/zenodo.23693922
resources:
- kind: xlsx
  title: REN21 Policy Database
  label: Download spreadsheet
  url: /assets/xlsx/2026_ren21_policy_database.xlsx
  format: XLSX
  local: true
  external: false
  primary: true
- kind: xlsx
  title: REN21 Database Taxonomy with description
  label: Download spreadsheet
  url: /assets/xlsx/2026_ren21_database_taxonomy_with_description.xlsx
  format: XLSX
  local: true
  external: false
- kind: readme
  title: REN21 Policy Database — README
  label: Read README
  url: /assets/readme/2026_ren21_policy_database_readme.md
  format: MD
  local: true
  external: false
- kind: landing
  title: Visit publication page
  label: Visit publication page
  url: https://zenodo.org/records/23693922
  format: Web
  local: false
  external: true
- kind: landing
  title: DOI
  label: View DOI
  url: https://doi.org/10.5281/zenodo.23693922
  format: Web
  local: false
  external: true
---

## README {#readme}

REN21 Policy Database — README

Companion workbook: REN21 Policy Database.xlsx

Organisation: REN21

Documentation prepared: 21 October 2026

Documentation basis: Inspection of the supplied workbook. This date is the date of this README, not a database-wide policy verification date.



**1. About the database**

The REN21 Policy Database brings together information on policies, targets, strategies, financial measures and other instruments relevant to renewable energy and the transition towards a renewables-based economy. It supports exploration of the policy landscape across jurisdictions, energy carriers, technologies, sectors and wider economic, social and environmental themes.



The workbook combines policy descriptions, quantitative information where available, classifications and references to underlying sources. Its provenance fields include earlier REN21 policy tables and external datasets, alongside government documents, legislation, official announcements, studies and media reporting.



Coverage extends beyond measures explicitly labelled as renewable energy policy. Records also concern electrification, energy efficiency, emissions reduction, infrastructure, storage, energy access, affordability, industrial development and other enabling conditions. The presence of a record does not establish that the measure is exclusively renewable, has been implemented successfully, or has delivered a measured outcome.



The database is a research resource and historical compilation. It should not be treated as a complete inventory of all policies worldwide or as a continuously verified register of current legislation.



**2. Quick start**

1\. Open the workbook and select the visible Policies worksheet.

2\. Use the filters in row 1 to select jurisdictions, policy types, sectors, technologies or themes.

3\. Read the full Policy Description, together with Quantity, Unit, relevant dates and Notes.

4\. Check Status and any accompanying status information. Do not assume that a recorded status remains current.

5\. Follow Reference and, where relevant, Status Source to verify the underlying evidence.

6\. For quantitative analysis, work on a copy, standardise categories and dates, define how records will be counted, and document any corrections.

For programmatic imports, explicitly select Policies and columns A:AH. Do not import the first worksheet by default: it is a hidden working sheet with a different structure.



**3. What a record represents**

A row is a recorded policy-related entry. It may describe a whole instrument, a specific target or provision, a technology-specific component, a financial allocation, or an update to a measure.



One law or strategy can therefore appear in several rows. Conversely, one row may cover several sectors or technologies. Different targets, implementation phases, years or jurisdictions may be recorded separately.



A row count is not automatically a count of unique policies. Counts of countries, instruments, targets and policy provisions require different grouping rules. The main sheet does not contain a dedicated unique record identifier. When preparing an analytical copy, create an identifier and retain the original worksheet row number and workbook version for traceability. Row numbers alone will change if the file is sorted or edited.



**4. Coverage and classification**

Geography

Recorded geographical levels include national, state/province, city/municipality, regional and international. Use Jurisdiction together with Geographical Scope. Regional instruments should not automatically be counted as separate national measures for every member country.



The Region field is an existing classification, not a documented standard geographical coding system. Values include Europe, Asia, Africa, Latin America and the Caribbean, North America, Middle East and North Africa, Oceania and World, with some variants. Do not assume these categories correspond exactly to another regional taxonomy.

Policy instruments

Common Policy Type values are target, fiscal/financial, regulation/mandate, strategy/roadmap, guideline and standard. Policy Sub-Type provides additional detail, such as renewable energy shares, capacity, fuel blends, net zero, grants, subsidies, taxes, tenders, auctions, feed-in tariffs and net metering.



These labels describe how entries have been classified in the workbook. They are not a hierarchy of policy strength, legal enforceability or effectiveness. Targets can appear within strategies, and individual instruments can contain several kinds of provisions.

Energy and technology

Carrier includes power/electricity, heat, fuel, hydrogen and broader labels such as energy and emission. The latter are analytical categories rather than physical energy carriers.



Sources \& Enablers \& Materials includes renewable energy sources as well as efficiency, infrastructure, storage, minerals, low-carbon categories and fossil fuels. The two following fields provide more detailed sub-types and attributes. Classification as low carbon does not establish that a measure is renewable-based.

Sectors and themes

Sector includes agriculture, building, industry, transport and economy-wide, including combinations. Sectoral sub-fields identify more specific activities, such as road transport, aviation, residential buildings or manufacturing.



Thematic Focus describes broader purposes or policy concerns. Examples include renewables uptake, electrification, emissions reduction, energy affordability, community energy, permitting, governance, local value creation and renewable energy integration/flexibility.



These descriptions are a practical guide inferred from field names and observed entries. The workbook does not include a comprehensive, formally approved taxonomy manual.



**5. Data dictionary: Policies**

Header spellings below reproduce the workbook. Column M has a leading space in its header:  Thematic Focus.

Column	Exact field name	Meaning and interpretation

A	Jurisdiction	Country, regional grouping, state, province, city or other geographical entity associated with the entry. Not an ISO country code.

B	Geographical Scope	Geographical level of application. Check alongside Jurisdiction before comparing or counting entries.

C	Region	Broad geographical grouping assigned in the database. Standardise variants before aggregation.

D	Policy Short Description	Brief summary or label. Often blank; use the full description where absent. Not a unique policy title or identifier.

E	Policy Type	Broad instrument category, such as target, fiscal/financial or regulation/mandate.

F	Policy Sub-Type	More specific instrument or target classification. May be N/A, blank or require interpretation alongside the policy description.

G	Quantity	Recorded magnitude, target, allocation, rate or other numerical information. Contains numbers, numeric text and non-numeric entries; it is not a single comparable variable.

H	Unit	Unit associated with Quantity, such as %, MW, GW, TWh, currency, vehicle counts or charging stations. Includes units with embedded scaling or denominators.

I	Target year	Intended year for reaching a target or milestone. Distinct from announcement, enactment and expiry.

J	Year announced	Recorded announcement year. Some entries require validation; do not assume every value is a valid historical year.

K	Year Enacted	Recorded enactment year. Verify whether the source refers to adoption, entry into force or implementation.

L	End date	Recorded end or expiry of a measure. Often represented as a year rather than a full date. A blank does not establish indefinite validity.

M	Thematic Focus	One or more thematic classifications. The literal header begins with a space.

N	Policy Description	Main narrative explaining the measure, target or development. Essential for interpreting quantitative values and classifications.

O	Carrier	Energy carrier or broader analytical category to which the measure relates. May contain multiple values.

P	Sources \& Enablers \& Materials	Relevant energy sources, enabling technologies, infrastructure or materials. Not limited to renewables.

Q	Source/Enabler Sub-Type	Additional technology or enabling-system detail, such as PV, electric vehicles, charging infrastructure, batteries or electricity grids.

R	Source/Enabler Attributes	Further characteristics, such as rooftop, decentralised, advanced biofuel or other technology attributes.

S	Sector	Broad sector or sectors covered by the measure. economy-wide is a recorded classification, not proof of explicit coverage of every sector.

T	Sub-Sector	More specific activity or market segment, such as road, aviation, residential or manufacturing.

U	Sub-Sector Attributes	Further sector characteristics, such as passenger, freight, new, existing or renovation. Meaning depends on the associated sector.

V	Status	Recorded policy stage or condition, such as in place, announced, ended, proposed/in discussion, in law or declaration/pledge.

W	Status description	Supporting narrative or qualifier for the recorded status. May be blank or repeat the status.

X	Status year	Intended year associated with the status information. Contains some non-year text and requires validation before date-based analysis.

Y	Status Source	Citation or source supporting the status assessment. May be a citation string rather than a single URL.

Z	Source Type	Type of evidence used, such as policy document, government website, official press release, third-party study or media article.

AA	Document Type	Classification of the underlying instrument or document, such as legislation, official strategy, official programme or declaration/pledge.

AB	Document Title	Title of the underlying document or instrument where recorded. Useful for identifying related records, but not guaranteed to be unique or standardised.

AC	Dataset	Contributing dataset, collection or provenance label where recorded. A blank does not establish that the entry was independently collected.

AD	Reference	Main source citation or link. Consult it to verify the policy content and context. Source accessibility has not been checked for this README.

AE	Notes	Additional context, methodological qualifications or research notes. May contain information necessary to interpret the entry.

AF	Date Added	Recorded entry date where available. Contains mixed date representations and is not necessarily a last-review date.







**6. Reading values correctly**

Blank cells and missing-value labels

The workbook uses blank cells, N/A, n/a, not specified and repeated combinations such as N/A; N/A. Their meanings are not consistently defined across all fields.



Preserve the original values. In a cleaned copy, distinguish missing information from explicitly inapplicable information wherever the evidence permits. Do not convert these entries to zero. Absence of a record or a field value is not evidence that no policy exists.

Multiple classifications

Many fields contain semicolon-separated lists, for example industry; transport or solar; storage. When filtering for transport, include records in which transport is one of several tokens, not only cells that equal transport.



Trim spaces and standardise labels before grouping. For analysis by category, multi-valued fields can be expanded into separate records in a derived table, but retain the original record identifier. An entry covering two sectors should not become two unique policies in the overall total.



Do not assume that the first token in one classification column necessarily maps to the first token in the next column. The workbook does not document a consistent positional mapping across these lists.

Quantities and units

Always interpret Quantity + Unit + Policy Description + relevant year together. A number may describe a renewable share, capacity target, funding amount, tax rate, vehicle target or another metric.

\- Do not sum quantities across different units, currencies, years or policy purposes.

\- Distinguish capacity from generation, funding commitments from expenditure, and targets from achieved outcomes.

\- Check whether currency units refer to individual units, millions or billions; $ alone does not identify a currency.

\- For percentages, verify the denominator and representation. In the main sheet, 0.2 with unit % can mean 0.2%, not 20%. The older working sheets also contain fractional representations, such as 0.55 for a stated 55% target. Do not apply one conversion rule across the workbook.

\- If the numerical field conflicts with the description, flag the record and check the cited source before correcting it.

Dates and status

Announcement, enactment, target, end and status years answer different questions. A future target year does not establish that a measure is still in force. An in place label records an assessment made during compilation; it is not a live verification.



Date Added mixes Excel date values and text dates, including apparent month/day/year and day/month/year conventions. Values such as 04/06/2026 are ambiguous without additional context. Preserve the original date string and only convert it to ISO format (YYYY-MM-DD) when the interpretation is established.



The workbook contains entries associated with 2026, but it does not specify a single verified coverage cutoff or uniform last-review date. Raw year ranges should not be presented as verified coverage: for example, the numeric values in Year announced include 2050 and require review.



**7. Provenance and verification**

Use the following fields together to trace a record:

1\. Reference — main evidence for the measure.

2\. Document Title and Document Type — underlying instrument or document.

3\. Source Type — kind of evidence consulted.

4\. Dataset — contributing collection where recorded.

5\. Status Source, Status year and Status description — evidence about the recorded status.

6\. Notes and review comments — qualifications or unresolved questions.

Observed provenance labels include IEA policy resources, Net Zero Tracker, the NDC Registry, UNFCCC, World Bank resources, IISD subsidy inventories, REN21 working collections and other sources. This is not an exhaustive list, and the presence of a label does not by itself establish reuse rights or a formal partnership.



For a current policy assessment, consult the original document and any later amendments, repeal notices or implementation guidance. If a link is unavailable, search by the document title and issuing authority and record any replacement source. No live source verification was performed in preparing this README.



**8. Data quality and limitations of this release**

The following observations refer to the supplied workbook, not to a comprehensive validation of its policy content:

Observation	Implication for users

Three exact duplicate excess rows across the 34 main fields	Review duplicates before counting. This check does not detect every overlap, revision or repeated instrument.

Inconsistent case, whitespace and spellings	Normalise categories using an explicit mapping. Examples include national , National, and emissions reduciton.

Mixed numeric and text values	Validate field types before calculations. Preserve source values separately from conversions.

Non-year text in Status year	Do not parse the entire column as a clean year field. Some entries contain document titles or status wording.

Quantitative discrepancies	For example, Policies row 1001 records 7.71 GW while its description refers to 3,705 MW. This requires source verification; this README does not resolve the discrepancy.

Incomplete descriptions and references	Six records have a blank Policy Description and 36 have a blank Reference. These are blank-cell counts, not a count of all unusable evidence.

Sparse short descriptions	3,015 records have no Policy Short Description; a blank short description does not mean the full description is missing.

Internal review material remains	Comments and taxonomy questions indicate areas needing interpretation. They do not constitute a uniform quality-control status.

No dedicated stable record ID	Derived analyses should create traceable identifiers and retain the source snapshot.

Uneven and evolving coverage	Differences in record counts can reflect research coverage, reporting availability and record granularity, as well as policy activity.





Do not use unadjusted record counts to rank policy ambition or effectiveness. A country with more rows does not necessarily have stronger policy support. The workbook also does not provide a consistent measure of implementation, enforcement, expenditure or impact for every record.



The hidden Notes sheet contains historical row references. These should not be assumed to identify the same records in the current Policies sheet.



**9. Suggested analysis workflow**

1\. Preserve the source. Keep an unchanged copy of the workbook and record its version or repository identifier.

2\. Select the main table. Import Policies, columns A–AH, with row 1 as the header. Remove rows that are empty across all these fields.

3\. Add traceability. Record source sheet, original Excel row number and an analytical record ID.

4\. Clean without overwriting evidence. Trim whitespace, standardise category spellings and preserve raw values in separate fields or a source table.

5\. Define the population. Specify geographical levels, policy types, sectors and the treatment of proposed, ended or uncertain entries.

6\. Handle multi-valued fields. Split semicolon-separated labels only where needed, and avoid inflating overall counts.

7\. Review related entries. Compare jurisdiction, document title, reference, description, target year, quantity and unit before deciding whether rows are duplicates or distinct provisions.

8\. Validate quantitative values. Reconcile units, denominators, dates and narrative descriptions. Exclude unresolved values from calculations that depend on them.

9\. Check evidence. Verify the sources needed for the intended analysis, especially if reporting current policy status.

10\. Document the output. State whether results count records, instruments, targets or jurisdictions, and publish the cleaning rules and limitations alongside findings.



**10. Example uses**

Renewable electricity targets

Select entries with Policy Type target and Carrier containing power/electricity. Examine Policy Sub-Type, Quantity, Unit and Target year to separate capacity, generation and share targets. Check Geographical Scope and avoid combining targets that overlap within the same jurisdiction.

Transport electrification

Select records whose Sector includes transport, then review themes and technology fields for electrification, electric vehicles and charging infrastructure. Include multi-sector entries. Check the description to distinguish vehicle purchase incentives, charging support, manufacturing measures and wider transport strategies.

Affordability and community energy

Search Thematic Focus for energy affordability or community energy, then read the descriptions and notes to identify the intended beneficiaries and mechanisms. A thematic tag identifies relevance, not evidence that affordability or participation improved.

Country policy profiles

Filter Jurisdiction and review Geographical Scope. Group related provisions by the underlying document or instrument and distinguish adopted policies from proposals and pledges. For subnational analysis, establish an explicit mapping between local jurisdictions and countries rather than assuming the workbook supplies one.



**11. Reuse, attribution and citation**

Use the licence and access conditions accompanying the published dataset record. This README does not assign a licence or confirm clearance of third-party material. A reference to an external source does not transfer rights over that source's content or data.



Before redistributing a modified dataset, check the published dataset terms and relevant source-specific conditions. Cite both the REN21 database and the underlying policy document or external dataset when an analysis relies on a specific entry.



Suggested dataset citation format:

REN21. (\[Release year]). REN21 Policy Database (\[Version]) \[Data set]. \[Repository]. \[DOI or persistent URL].



Replace the bracketed elements with the metadata of the actual published release. Do not use the README preparation date as the release year unless that matches the repository record. For reproducibility, identify the version used and, where practical, the relevant worksheet and record or source-row identifiers.



**12. Maintenance and future updates**

For any future revision, retain the original source references and record the changes made. Useful additions would include stable record identifiers, separate date-added and date-last-verified fields, a documented taxonomy, consistent missing-value conventions and an explicit relationship between instruments and their individual provisions.



Record substantive corrections in a change log, including the affected record, previous value, revised value, evidence and review date. Preserve earlier releases so published analyses remain reproducible. Contact and stewardship information should be taken from the repository record; no continuing support arrangement is established by this README.



**13. Documentation scope**

This README describes the workbook supplied on 21 October 2026. It was prepared by examining worksheet structure, headers, record contents, category values, internal notes and selected data-quality characteristics. It does not certify the accuracy, completeness, legal status or current validity of every record. The workbook itself has not been altered as part of this documentation task.
