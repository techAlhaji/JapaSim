# JapaSim — Stage 7A Country Realism Research, Currency Accuracy & Scenario Architecture

**Last Verified:** `2026-12-14`  
**Scope:** Research and data architecture foundation for all 8 featured JapaSim destinations (no simulation engine or UI behavior modified in Stage 7A).

---

## 1. Authoritative Source Registry by Destination

| Destination | Primary Official Sources Verified |
| --- | --- |
| **Manchester, UK** | GOV.UK UKVI (`eVisa`, `Right to Rent`, `Student Visa`), GOV.UK HMRC (`PAYE`, `NINO`, `Council Tax`, `Tenancy Deposit Protection`), Ofgem (`Energy Price Cap`), NHS England, Transport for Greater Manchester (`Bee Network`), Bank of England |
| **Toronto, Canada** | Government of Canada (`Service Canada SIN`, `IRCC Off-Campus Work`, `CICIC`), Canada Revenue Agency (`Newcomers`, `Ontario 13% HST`), Government of Ontario (`OHIP`, `Residential Tenancies Act`), Toronto Transit Commission (`TTC/PRESTO`), Bank of Canada |
| **Berlin, Germany** | Berlin.de Service Portal (`Anmeldung / Bürgeramt`), Bundeszentralamt für Steuern (`Steuer-ID`), ARD ZDF Deutschlandradio Beitragsservice (`Rundfunkbeitrag`), Federal Ministry of Justice (`BGB §551 Mietkaution`), Make it in Germany (`GKV/PKV`, `Student Work`), BVG Berlin (`Deutschlandticket`), European Central Bank |
| **Houston, USA** | Social Security Administration (`SSA Noncitizen SSN`), Internal Revenue Service (`Form 1040-NR/8843`, `F-1 FICA Exemption`), Texas Comptroller (`0% State Income Tax`, `8.25% Houston Sales Tax`), HealthCare.gov (`Deductibles`), METRO Houston, Texas DPS, USCIS (`OPT`), Public Utility Commission of Texas (`Power to Choose`), Federal Reserve (`uscurrency.gov`) |
| **Dubai, UAE** | UAE Government Portal (`u.ae` — `Emirates ID`, `0% Personal Income Tax / 5% VAT`), MoHRE (`Labour Contracts & WPS`), ILOE Official Portal (`iloe.ae`), Dubai Land Department (`Ejari`), DEWA (`Move-In Deposits & 5% Municipality Housing Fee`), RTA Dubai (`Nol Card`), Dubai Health Authority (`DHA`), Central Bank of the UAE |
| **Dublin, Ireland** | Irish Immigration Service (`ISD — IRP Card`), Gov.ie (`PPSN / MyWelfare.ie`), Revenue Ireland (`PAYE`, `Emergency Tax`, `USC`, `Rent Tax Credit`), Residential Tenancies Board (`RTB`), Transport for Ireland (`TFI Leap Card`), HSE Ireland, Citizens Information Ireland, European Central Bank |
| **Sydney, Australia** | Australian Taxation Office (`TFN`, `Superannuation`, `July Tax Returns`), Services Australia (`Medicare & RHCA`), Australian Department of Home Affairs (`OSHC/OVHC`, `Subclass 500 48-hr Cap`), NSW Fair Trading (`Rental Bonds Online — 4-Week Cap`), Transport for NSW (`Opal Card`), Fair Work Ombudsman (`Award & Penalty Rates`), Reserve Bank of Australia |
| **Kigali, Rwanda** | IremboGov (`Visas & Permits`), Directorate General of Immigration and Emigration (`DGIE`), National Identification Agency (`NIDA Foreigner ID`), Rwanda Revenue Authority (`PAYE`), Rwanda Social Security Board (`RSSB`, `RAMA`, `Mutuelle de Santé / CBHI`), Rwanda Utilities Regulatory Authority (`RURA / Tap&Go`), National Bank of Rwanda (`BNR — RWF 0 decimals`) |
| **Nigeria (Departure Base)** | Central Bank of Nigeria (`CBN — NGN Currency & Licensed IMTO Remittance Framework`) |

---

## 2. Centralized ISO 4217 Currency Reference

Implemented in `backend/data/currencies.py` and mirrored in `frontend/src/lib/currencies.ts`:

| Destination | ISO Code (Numeric) | Currency Name | Symbol & Display | Major / Minor Unit | Decimals | Locale | Everyday Cash Note |
| --- | --- | --- | --- | --- | :---: | --- | --- |
| Manchester | `GBP` (`826`) | Pound Sterling | `£1,234.56` | pound / penny (100) | `2` | `en-GB` | Polymer notes; 1p coins still circulate |
| Toronto | `CAD` (`124`) | Canadian Dollar | `C$1,234.56` | dollar / cent (100) | `2` | `en-CA` | 1¢ penny withdrawn; cash rounds to 5¢ |
| Berlin | `EUR` (`978`) | Euro | `1.234,56 €` | euro / cent (100) | `2` | `de-DE` | Dot thousands, comma decimals, suffix `€` |
| Dublin | `EUR` (`978`) | Euro | `€1,234.56` | euro / cent (100) | `2` | `en-IE` | Comma thousands, dot decimals, prefix `€`; 5c voluntary cash rounding |
| Houston | `USD` (`840`) | US Dollar | `$1,234.56` | dollar / cent (100) | `2` | `en-US` | Shelf prices exclude 8.25% sales tax + tips |
| Dubai | `AED` (`784`) | UAE Dirham | `AED 1,234.50` | dirham / fils (100) | `2` | `en-AE` | Circulating coins start at 25 fils; pegged at 3.6725 AED/USD |
| Sydney | `AUD` (`036`) | Australian Dollar | `A$1,234.56` | dollar / cent (100) | `2` | `en-AU` | 1c/2c withdrawn; cash rounds to 5c; rents quoted **weekly** |
| Kigali | `RWF` (`646`) | Rwandan Franc | `RWF 125,000` | franc / centime (obsolete) | **`0`** | `en-RW` | **0 decimal places** in ISO 4217, retail, MoMo, and RRA PAYE |
| Lagos (Base) | `NGN` (`566`) | Nigerian Naira | `₦18,000,000` | naira / kobo (100) | `2` | `en-NG` | Whole Naira used in everyday relocation budgets |

---

## 3. Obsolete vs. Current Terminology Identified

Implemented in `backend/data/terminology.py` (49 verified entries across all 8 destinations):

- **UK:** `BRP` (Biometric Residence Permit) is **obsolete** (expired 31 Dec 2024) → replaced by **UKVI eVisa & Share Code**.
- **Canada (Ontario):** `OHIP 3-Month Waiting Period` is **obsolete** for eligible Ontario residents → replaced by **immediate OHIP eligibility** (while international students remain ineligible and use UHIP).
- **Germany:** `GEZ` is **obsolete** → replaced by **Rundfunkbeitrag** (ARD ZDF Deutschlandradio Beitragsservice).
- **Ireland:** `GNIB Card` is **obsolete** → replaced by **IRP Card** (Irish Residence Permit).
- **Rwanda:** `Rwandan Centime` is **obsolete / non-circulating** → replaced by **whole Rwandan Francs (0 decimals)**.

Conditional vs. universal applicability is explicitly enforced: e.g. `Council Tax` (exempt for full-time student-only households), `OHIP` (PR/eligible full-time workers, not international students), `FICA` (nonresident F-1 students exempt in first 5 calendar years), `ILOE` (employed workers only), `Medicare` (Nigeria has no RHCA with Australia; temporary visa holders require OSHC/OVHC), and `Mutuelle de Santé` (primarily citizens/qualifying residents; expats typically use RAMA/private cover).

---

## 4. Structured Scenario Data Architecture

Implemented in `backend/data/realism_schemas.py` and `backend/data/scenarios/` (**120 total scenario candidates**, exactly **15 per destination**):

- **All 5 required categories** covered in every destination: `financial`, `administrative`, `employment_education`, `social_personal`, and `positive_opportunity`.
- **Explicit financial effect taxonomy:** `one_time_expense`, `recurring_expense`, `one_time_income`, `recurring_income`, `percentage_change`, and `non_financial`.
- **Zero fabricated costs:** Statutory figures verified from official authorities are marked `cost_status="verified_official"` (e.g., Germany `€18.36` Rundfunkbeitrag, Germany `€300` Deutschlandstipendium, Ireland `€300` IRP fee & `40%` Emergency Tax, UAE `AED 2,000` DEWA apartment deposit & `AED 5–10/mo` ILOE & `5%` VAT & `0%` PIT, Ontario `13%` HST, Texas `0%` state tax & `8.25%` Houston sales tax, US `7.65%` F-1 FICA exemption, Australia `47%` no-TFN withholding). Variable market costs (private rent, utilities, flights, clinic bills, remittances) are explicitly marked `cost_status="research_pending"` with `amount_min=None, amount_max=None` rather than invented numbers.
- **Future Stage 7B readiness:** Schema includes `trigger_conditions`, `recurring_effect`, `duration`, and `follow_up_conditions` to support multi-event monthly scheduling and cross-month chains without changing Stage 3–6 simulation behavior today.

---

## 5. Stage 7A Closeout Hardening & Honest Research Gaps

### Schema & Determinism Hardening (7A-C1 & 7A-C2)
- **Recurrence & Duration Invariants:** `ScenarioCandidate` enforces Pydantic `@model_validator` rules ensuring `recurring_expense` / `recurring_income` require recurring/multi-month/ongoing duration and `applies_to_future_months=True`, while `one_time_expense` / `one_time_income` forbid `applies_to_future_months=True`. All 23 misaligned scenarios across the 120-record library were individually reconciled to match true domain intent (`ca_tor_15` -> 4-month co-op `multi_month`; `us_hou_13` -> `non_financial` structural advantage; `au_syd_06` -> `ongoing` wage impact; `ae_dxb_03` -> `one_time` DEWA deposit).
- **Typed Trigger Specifications:** Replaced ad-hoc string lists with validated `TriggerSpec(min_month, max_month, calendar_months, required_flags, excluded_flags, pathway_overrides)` mapped via an explicit controlled vocabulary (`_MONTH_RANGE_TRIGGERS`, `_CALENDAR_MONTH_TRIGGERS`, `_LEGACY_FLAG_MAP`) with zero substring matching.
- **Percentage Base Semantics:** Every `percentage_change` effect declares an explicit `percentage_base` (`gross_monthly_income`, `taxable_spending`, etc.), and non-percentage effects forbid stray `percentage_delta`/`percentage_base` metadata.
- **Dependency & Choice Controls:** Added `max_occurrences`, `prerequisite_ids`, `mutually_exclusive_with`, and `ScenarioChoice.follow_up_ids`/`triggers_flag`, validated both per-model (no self-dependencies or contradictions) and across the full registry via `validate_scenario_registry()`.

### Source Corrections & Statutory Re-Verification (7A-H1 & 7A-H2)
- **8 Mismatched Source Citations Replaced:** `ca_tor_06` (Toronto Hydro + OESP), `ca_tor_12` (Settlement.Org, secondary IRCC/Ontario-funded), `us_hou_12` (City of Houston Office of New Americans), `ae_dxb_12` (u.ae Mental Health), `au_syd_10` (AER Energy Made Easy), `au_syd_12` (Study NSW Wellbeing), `rw_kgl_12` (RGB Umuganda), `rw_kgl_15` (HEC Rwanda Scholarships).
- **Directly Re-Verified Statutory Figures:** Germany `€18.36/mo` Rundfunkbeitrag (`de_ber_03`), Germany `€300/mo` Deutschlandstipendium (`de_ber_15`), Ireland `€300` IRP fee (`ie_dub_01`), Ireland `40%` Emergency Tax (`ie_dub_02`), UAE `AED 2,000` DEWA apartment deposit (`ae_dxb_03`), UAE `AED 5–10/mo` ILOE (`ae_dxb_04`), Australia `47%` ATO no-TFN withholding (`au_syd_01`), Ontario `13%` HST (`ca_tor_04`), US `7.65%` F-1 FICA exemption (`us_hou_05`), Houston `8.25%` sales tax (`us_hou_08`), UAE `5%` VAT (`ae_dxb_10`).
- **Remaining Portal-Level URLs:** Some government portals (e.g., `cbn.gov.ng`, `irembo.gov.rw`, `rtb.ie`, `rura.rw`, `migration.gov.rw`, `nida.gov.rw`, `mohre.gov.ae`, `dha.gov.ae`) serve dynamic SPA/index pages rather than permanent deep links; these remain portal-level rather than fabricated deep URLs.

### Remaining Research Gaps & Stage 7B/7C Integration Notes
1. **Variable Market Costs (`research_pending`):** Private rental deposits, regional utility tariffs, private health/auto insurance premiums, and remittance transfer spreads fluctuate by season, neighborhood, and provider. They remain unhardcoded (`research_pending`) until Stage 7B calibrates deterministic city-relative multipliers or verified band tables.
2. **Existing 2-Decimal Engine Rounding (`Stage 7B/7C`):** `backend/agent/engine.py` currently uses 24 `round(..., 2)` calls and `frontend/src/lib/api.ts` uses `en-US` formatting. Intentionally untouched during Stage 7A Closeout; Stage 7B/7C will wire `CURRENCY_BY_CODE` / `formatLocalizedCurrency` so `RWF` renders and rounds to 0 decimals and Berlin `EUR` uses `de-DE` formatting.
3. **Sub-National Differences:** Several rules are strictly sub-national (England Right to Rent, Ontario RTA/OHIP, Texas 0% state tax, NSW 4-week bond, Dubai Ejari/DEWA) and are explicitly tagged in `regional_qualification`.
