from __future__ import annotations

from typing import Any, Dict, List, Tuple

from data.realism_schemas import ScenarioCandidate, SourceReference
from data.scenarios._builder import make_scenario
from data.world_countries import WORLD_COUNTRIES, WorldCountryFact

VERIFIED_DATE = "2026-12-16"


def _round_local(val: float, precision: int) -> float:
    if precision == 0:
        if val >= 1_000_000:
            return float(round(val / 50_000.0) * 50_000)
        if val >= 100_000:
            return float(round(val / 5_000.0) * 5_000)
        if val >= 10_000:
            return float(round(val / 500.0) * 500)
        if val >= 1_000:
            return float(round(val / 50.0) * 50)
        return float(max(1, round(val)))
    return round(val, 2)


def _build_country_bundle(
    c: WorldCountryFact,
) -> Tuple[List[ScenarioCandidate], Dict[str, Dict[str, Any]]]:
    burn = c.monthly_rent + c.monthly_groceries + c.monthly_transit + c.monthly_utilities
    prec = c.decimal_precision
    amt = lambda frac: _round_local(burn * frac, prec)
    prefix = f"{c.country_code.lower()}_{c.id}"
    src = SourceReference(
        authority=c.official_authority,
        title=f"{c.country} Official Residency, Work & Living Guidance",
        url=c.official_url,
        source_tier="official",
        verified_at=VERIFIED_DATE,
    )

    scenarios: List[ScenarioCandidate] = []
    pidgin: Dict[str, Dict[str, Any]] = {}

    def add(
        *,
        suffix: str,
        title_en: str,
        title_pg: str,
        desc_en: str,
        desc_pg: str,
        category: str,
        pathways: List[str],
        likelihood: str,
        severity: str,
        triggers: List[str],
        effect_type: str,
        cost_status: str,
        min_frac: float | None,
        max_frac: float | None,
        duration: str,
        stress_dir: str,
        stress_note: str,
        choices: List[Tuple[str, str, str, str, str, str]],  # id, en_lbl, pg_lbl, stress, en_sum, pg_sum
        recurring_months: int | None = None,
        applies_future: bool = False,
    ) -> None:
        sid = f"{prefix}_{suffix}"
        en_choices = [
            (cid, en_lbl, en_sum, effect_type, cstress)
            for (cid, en_lbl, _pg_lbl, cstress, en_sum, _pg_sum) in choices
        ]
        scenarios.append(
            make_scenario(
                id=sid,
                destination_id=c.id,
                country_code=c.country_code,
                title=title_en,
                description=desc_en,
                category=category,  # type: ignore[arg-type]
                pathways=pathways,  # type: ignore[arg-type]
                likelihood=likelihood,  # type: ignore[arg-type]
                severity=severity,  # type: ignore[arg-type]
                triggers=triggers,
                effect_type=effect_type,  # type: ignore[arg-type]
                currency=c.currency_code if effect_type != "non_financial" else None,
                cost_status=cost_status,  # type: ignore[arg-type]
                basis_note=f"Calibrated to verified {c.city_name}, {c.country} living costs ({c.currency_code}).",
                amount_min=amt(min_frac) if min_frac is not None else None,
                amount_max=amt(max_frac) if max_frac is not None else None,
                stress_dir=stress_dir,  # type: ignore[arg-type]
                stress_note=stress_note,
                recurring_future=applies_future,
                recurring_months=recurring_months,
                recurring_desc=f"{c.city_name} multi-month effect" if applies_future else None,
                duration=duration,  # type: ignore[arg-type]
                choices=en_choices,  # type: ignore[arg-type]
                regional_qualification=f"Specific newcomer reality for {c.city_name}, {c.country} ({c.country_code}).",
                sources=[src],
            )
        )
        pidgin[sid] = {
            "title": title_pg,
            "description": desc_pg,
            "choices": {
                cid: {"label": pg_lbl, "summary": pg_sum}
                for (cid, _en_lbl, pg_lbl, _cstress, _en_sum, pg_sum) in choices
            },
        }

    # 1. Administrative - Registration & Local ID
    add(
        suffix="01_admin_id_registration",
        title_en=f"{c.admin_agency}: {c.admin_id_name} Queue",
        title_pg=f"{c.admin_agency} Queue: {c.admin_id_name} Setup",
        desc_en=f"Arriving in {c.city_name}, {c.country} means securing your {c.admin_id_name} through {c.admin_agency} before local banking, payroll, and mobile contracts unlock smoothly.",
        desc_pg=f"As you land {c.city_name}, {c.country}, you gats sort your {c.admin_id_name} with {c.admin_agency} before local bank account, salary, and SIM contract go open sharp-sharp.",
        category="administrative",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="high",
        triggers=["month_1_to_3"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.06,
        max_frac=0.16,
        duration="one_time",
        stress_dir="increase",
        stress_note=f"Navigating {c.admin_agency} paperwork creates early arrival pressure.",
        choices=[
            ("A", f"Book Early {c.admin_agency} Slot With Complete Document Pack", f"Book {c.admin_agency} Slot Sharp-Sharp With Full Paper", "decrease", f"Unlocks {c.admin_id_name} and local banking without delays.", f"Dey open {c.admin_id_name} and local bank without story."),
            ("B", f"Use International Multi-Currency Card While Waiting", f"Manage Foreign Card As You Dey Wait Queue", "neutral", f"Keeps daily spending working while {c.admin_agency} processes your file.", f"Dey keep daily spend running as {c.admin_agency} dey process your file."),
            ("C", f"Postpone {c.admin_id_name} Filing Past Statutory Window", f"Bone {c.admin_id_name} Registration Till Later", "increase", f"Risks late penalties and blocked payroll in {c.city_name}.", f"Fit trigger late fine and block salary for {c.city_name}."),
        ],
    )

    # 2. Financial - Local Housing Market Reality
    add(
        suffix="02_housing_lease_pressure",
        title_en=f"{c.city_name} Rental Market & Lease Terms ({c.housing_districts})",
        title_pg=f"{c.city_name} House Rent & Lease Wahala ({c.housing_districts})",
        desc_en=f"{c.housing_reality}. Choosing where to settle between central {c.city_name} and commuter hubs like {c.housing_districts} shapes your entire Year-1 burn.",
        desc_pg=f"For {c.city_name}: {c.housing_reality}. How you choose between central town and {c.housing_districts} go determine how fast your {c.currency_code} go burn.",
        category="financial",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="high",
        triggers=["month_1_to_4"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.14,
        max_frac=0.30,
        duration="one_time",
        stress_dir="increase",
        stress_note=f"Housing deposits and lease checks in {c.city_name} test early reserves.",
        choices=[
            ("A", f"Move to Commuter Hub ({c.housing_districts}) With Registered Lease", f"Carry Bag Go {c.housing_districts} With Legal Lease", "decrease", f"Cuts monthly {c.currency_code} housing pressure while staying compliant.", f"Dey cut monthly {c.currency_code} rent well while keeping paper clean."),
            ("B", f"Pay Verified Local Agent for Fast Central Flat Viewing", f"Pay Legit Agent Help You Lock Central Flat Fast", "neutral", f"Saves search time at an upfront {c.currency_code} fee.", f"Dey save search stress with upfront {c.currency_code} fee."),
            ("C", f"Extend Rolling Short-Stay Hotel in Central {c.city_name}", f"Continue Short-Stay Hotel Inside Central {c.city_name}", "increase", f"Drains your {c.currency_code} runway rapidly every week.", f"Dey chop your {c.currency_code} runway fast-fast every week."),
        ],
    )

    # 3. Financial - Local Transit Optimization
    add(
        suffix="03_local_transit_setup",
        title_en=f"{c.city_name} Mobility: {c.transit_system} vs. Daily Rides",
        title_pg=f"{c.city_name} Waka: {c.transit_system} vs. Daily Cab",
        desc_en=f"Mastering {c.transit_system} keeps daily movement around {c.city_name} predictable, whereas leaning on ride-hailing apps silently multiplies monthly transport burn.",
        desc_pg=f"Once you sabi {c.transit_system}, waka around {c.city_name} dey cheap well - if you dey enter cab every day, your {c.currency_code} go finish quick.",
        category="financial",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="moderate",
        triggers=["month_1_to_5"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.05,
        max_frac=0.13,
        duration="one_time",
        stress_dir="decrease",
        stress_note=f"Knowing {c.transit_system} restores daily independence.",
        choices=[
            ("A", f"Activate {c.transit_system} Monthly Plan Early", f"Load {c.transit_system} Monthly Pass Sharp-Sharp", "decrease", f"Locks in low, predictable commuting across {c.city_name}.", f"Dey lock cheap, steady transport across {c.city_name}."),
            ("B", f"Mix Public Transit Weekdays & Occasional Ride-Hailing", f"Combine Public Transit With Small Cab When Rain Fall", "neutral", f"Balances comfort with controlled {c.currency_code} spending.", f"Dey balance comfort and pocket well."),
            ("C", f"Rely on Surge-Priced Ride-Hailing Across {c.city_name}", f"Dey Order Surge Cab Everywhere for {c.city_name}", "increase", f"Quietly inflates monthly mobility burn.", f"Low-key dey drain your monthly money."),
        ],
    )

    # 4. Financial - Healthcare Access
    add(
        suffix="04_healthcare_access",
        title_en=f"{c.country} Healthcare Onboarding: {c.healthcare_system}",
        title_pg=f"{c.country} Hospital Matter: {c.healthcare_system}",
        desc_en=f"An unexpected clinic visit or prescription in {c.city_name} puts {c.healthcare_system} to the test - enrolling properly prevents steep uninsured private bills.",
        desc_pg=f"Small body breakdown or pharmacy run for {c.city_name} go test your {c.healthcare_system} - if you register early, private hospital bill no go shock you.",
        category="financial",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="moderate",
        triggers=["month_2_to_7"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.07,
        max_frac=0.18,
        duration="one_time",
        stress_dir="increase",
        stress_note=f"Healthcare bills in {c.country} catch unprepared newcomers off guard.",
        choices=[
            ("A", f"Complete {c.healthcare_system} Enrolment & Use Panel Clinic", f"Register {c.healthcare_system} Cleanly & Use Approved Clinic", "decrease", f"Keeps medical care affordable and visa-compliant in {c.country}.", f"Dey keep hospital bill low and visa paper intact for {c.country}."),
            ("B", f"Pay Out-of-Pocket at Local Walk-In Clinic for Fast Care", f"Pay Cash for Nearby Clinic Make Body Recover Quick", "neutral", f"Quick treatment at moderate {c.currency_code} outlay.", f"Sharp treatment with moderate {c.currency_code} bill."),
            ("C", f"Delay Medical Care & Skip Health Cover", f"Bone Hospital & Leave Health Cover Unpaid", "increase", f"Worsens health and risks steeper emergency bills.", f"Fit scatter health and bring bigger emergency bill."),
        ],
    )

    # 5. Social/Personal - Local Climate Adaptation
    add(
        suffix="05_climate_adaptation",
        title_en=f"{c.city_name} Seasonal Weather & Utility Reality",
        title_pg=f"{c.city_name} Weather Shock & Light/Heating Bill",
        desc_en=f"Newcomers from Lagos quickly feel {c.climate_reality} - requiring proper seasonal gear and smart apartment utility habits in {c.city_name}.",
        desc_pg=f"Person wey just land from Lagos go feel am: {c.climate_reality} - you gats buy proper gear and manage house light/heat well for {c.city_name}.",
        category="social_personal",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="moderate",
        triggers=[c.climate_months],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.08,
        max_frac=0.20,
        duration="one_time",
        stress_dir="increase",
        stress_note=f"Seasonal weather extremes in {c.city_name} weigh on mood and utility bills.",
        choices=[
            ("A", f"Buy Smart Seasonal Gear & Optimize Apartment Energy", f"Buy Correct Weather Gear & Control House Energy", "decrease", f"Protects health and keeps utility bills controlled.", f"Dey protect body well and keep utility bill calm."),
            ("B", f"Split Utility Upgrades With Flatmates", f"Share Utility Cost With Flatmates", "neutral", f"Moderate spend with steady comfort.", f"Balanced spending with steady comfort."),
            ("C", f"Ignore Weather Prep & Blast Heating/AC Continuously", f"No Prepare & Leave Heater/AC On 24/7", "increase", f"Triggers steep utility bills and seasonal fatigue.", f"Dey blow up utility bill and add plenty stress."),
        ],
    )

    # 6. Financial - Groceries & Home Cooking
    add(
        suffix="06_grocery_market_adaptation",
        title_en=f"{c.city_name} Supermarket Sticker Shock vs. Local Markets",
        title_pg=f"{c.city_name} Food Price Shock vs. Local Market Run",
        desc_en=f"Converting every supermarket receipt in {c.city_name} back into Naira causes instant panic - learning local discount grocers and weekly meal prep stabilizes your {c.currency_code} food burn.",
        desc_pg=f"If you dey convert every {c.city_name} supermarket receipt enter Naira, your BP go rise - learning discount market and Sunday meal-prep go save your {c.currency_code} well.",
        category="financial",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="moderate",
        triggers=["month_2_to_8"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.06,
        max_frac=0.15,
        duration="one_time",
        stress_dir="decrease",
        stress_note="Smart grocery habits bring major relief to monthly cashflow.",
        choices=[
            ("A", f"Switch to {c.city_name} Discount Grocers & Sunday Meal Prep", f"Buy From Discount Market & Cook Sunday Pot", "decrease", f"Cuts monthly food spend while eating well.", f"Dey cut monthly food money while still chopping better food."),
            ("B", f"Mix Home Cooking With Occasional Local Dining", f"Mix House Food With Small Weekend Outing", "neutral", f"Healthy balance between budget and morale.", f"Sweet balance between pocket and enjoyment."),
            ("C", f"Order Daily Delivery Apps Across {c.city_name}", f"Dey Order Food Delivery Every Day for {c.city_name}", "increase", f"Quietly eats a huge chunk of your {c.currency_code} runway.", f"Low-key dey chop big part of your {c.currency_code} savings."),
        ],
    )

    # 7. Social/Personal - Diaspora Community & Belonging
    add(
        suffix="07_diaspora_community_boost",
        title_en=f"{c.city_name} Nigerian Diaspora & Community Connection",
        title_pg=f"{c.city_name} Naija Community & Home Food Linkup",
        desc_en=f"{c.diaspora_note}. Spending a weekend cooking home dishes and swapping real {c.country} survival tips restores morale after weeks of settling in.",
        desc_pg=f"Gist for ground: {c.diaspora_note}. Weekend potluck with fellow Nigerians for {c.city_name} go cool your head and drop real update.",
        category="social_personal",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="low",
        triggers=["month_2_to_10"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.03,
        max_frac=0.08,
        duration="one_time",
        stress_dir="decrease",
        stress_note="Warm diaspora fellowship sharply reduces relocation loneliness.",
        choices=[
            ("A", f"Join {c.city_name} Diaspora Potluck & Share Groceries", f"Enter {c.city_name} Naija Potluck & Split Food Cost", "decrease", f"Big morale lift and trusted local contacts at low cost.", f"Big joy and solid local connect for small money."),
            ("B", f"Attend Free Professional Networking Meetup", f"Waka Go Free Career Networking Meetup", "decrease", f"Builds local friendships without denting your budget.", f"Dey build solid connect without touching savings."),
            ("C", f"Stay Isolated Indoors Working Nonstop", f"Lock Yourself Inside Room Dey Grind Alone", "increase", f"Saves a little cash today while deepening homesickness.", f"Dey save small change today but loneliness go choke."),
        ],
    )

    # 8. Social/Personal - Family Remittance Back to Nigeria
    add(
        suffix="08_lagos_family_remittance",
        title_en=f"{c.city_name} Remittance: Family Support Back to Lagos ({c.currency_code} → NGN)",
        title_pg=f"{c.city_name} Transfer: Naija Family Billing From Lagos ({c.currency_code} → NGN)",
        desc_en=f"Relatives back home celebrate your move to {c.city_name} and ask for urgent financial help - balancing family love with {c.country} rent requires clear boundaries and low-fee transfer rails.",
        desc_pg=f"People for house feel say since you dey {c.city_name}, money dey flow - you gats balance family love with {c.country} rent using cheap FX transfer.",
        category="social_personal",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="common",
        severity="moderate",
        triggers=["month_4_to_10"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.10,
        max_frac=0.24,
        duration="one_time",
        stress_dir="increase",
        stress_note="Cross-border family expectations carry real emotional weight.",
        choices=[
            ("A", f"Send a Capped, Planned Sum via Low-Fee FX Corridor", f"Wire Fixed Budgeted Sum via Cheap FX App", "neutral", f"Supports family reliably while protecting {c.city_name} rent.", f"Dey help house cleanly while keeping {c.city_name} rent safe."),
            ("B", f"Send Full Requested Amount Immediately", f"Wire Full Money Dem Ask Sharp-Sharp", "increase", f"Relieves family urgency while squeezing your {c.currency_code} buffer.", f"Dey settle house fast while choking your {c.currency_code} cushion."),
            ("C", f"Explain Your {c.country} Fixed Bills & Set Quarterly Plan", f"Yarn Truth About {c.country} Bills & Fix Quarterly Plan", "neutral", f"Builds sustainable long-term boundaries.", f"Dey set healthy long-term money boundary."),
        ],
    )

    # 9. Student-Exclusive - Statutory Work Rule & Study Balance
    add(
        suffix="09_student_visa_work_rule",
        title_en=f"{c.country} Student Visa Work Rule & Semester Balance",
        title_pg=f"{c.country} Student Visa Work Limit & Exam Balance",
        desc_en=f"As an international student in {c.city_name}, you must navigate {c.student_rule} - balancing compliant part-time earnings with academic progression.",
        desc_pg=f"As student for {c.city_name}, you gats obey rule well: {c.student_rule} - no allow hustle spoil your grades or visa.",
        category="employment_education",
        pathways=["student"],
        likelihood="common",
        severity="high",
        triggers=["month_2_to_9"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.09,
        max_frac=0.22,
        duration="one_time",
        stress_dir="increase",
        stress_note=f"Student work limits in {c.country} tighten term-time budgets.",
        choices=[
            ("A", f"Keep Compliant Campus / Part-Time Hours & Protect Grades", f"Do Legal Campus/Part-Time Hours & Guard GPA", "decrease", f"Keeps your {c.country} student permit 100% spotless.", f"Dey keep your {c.country} student visa 100% clean."),
            ("B", f"Arrange Official University Tuition Instalment Plan", f"Arrange Official School Fee Instalment Plan", "neutral", f"Smooths semester payments across your stay.", f"Dey spread school fee softly across semester."),
            ("C", f"Work Unauthorized Off-Book Shifts During Exam Week", f"Enter Illegal Cash Shift Inside Exam Week", "increase", f"Risks visa breach and failed courses.", f"Fit spoil your visa and crash your semester result."),
        ],
    )

    # 10. Student-Exclusive - Campus Opportunity / Stipend
    add(
        suffix="10_student_campus_stipend",
        title_en=f"{c.city_name} University Research / TA Stipend & Student Discounts",
        title_pg=f"{c.city_name} Campus Research Stipend & Student Discount Win",
        desc_en=f"Strong academic focus in {c.city_name} opens a paid campus assistantship or student grant - plus activating student transit and meal discounts cuts monthly burn.",
        desc_pg=f"Better study focus for {c.city_name} don open paid campus assistant role or grant - plus student transit and food discount go cool your burn.",
        category="positive_opportunity",
        pathways=["student"],
        likelihood="conditional",
        severity="low",
        triggers=["month_4_to_10"],
        effect_type="one_time_income",
        cost_status="estimate_range",
        min_frac=0.22,
        max_frac=0.45,
        duration="one_time",
        stress_dir="decrease",
        stress_note="Authorized campus stipends meaningfully extend student runway.",
        choices=[
            ("A", f"Accept Campus Assistantship & Save Stipend in {c.currency_code} Buffer", f"Collect Campus Role & Keep Stipend Inside {c.currency_code} Reserve", "decrease", f"Boosts student cashflow and academic CV legally.", f"Dey boost student pocket and CV legally."),
            ("B", f"Use Stipend to Pre-Fund Next Semester Study Materials", f"Use Stipend Settle Next Semester Books & Fees", "decrease", f"Removes future semester surprises.", f"Dey clear next semester headache early."),
            ("C", f"Spend Entire Stipend on Non-Essential Weekend Trips", f"Flex Full Stipend on Weekend Enjoyment", "neutral", f"Fun memory, zero extra survival cushion.", f"Sweet flex, zero reserve added."),
        ],
    )

    # 11. Job-Hunter-Exclusive - Local Sponsorship & Language Filter
    add(
        suffix="11_job_hunter_sponsor_filter",
        title_en=f"{c.city_name} Job Hunt: {c.country} Work-Permit & Hiring Filter",
        title_pg=f"{c.city_name} Job Hustle: {c.country} Sponsor & Hiring Wahala",
        desc_en=f"Job hunting in {c.city_name} runs straight into {c.job_hunter_barrier} - requiring smart targeting of licensed sponsors and local networking.",
        desc_pg=f"Job hunting for {c.city_name} get real hurdle: {c.job_hunter_barrier} - you gats target legit sponsors and build warm connect.",
        category="employment_education",
        pathways=["job_hunter"],
        likelihood="common",
        severity="high",
        triggers=["month_2_to_9"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.10,
        max_frac=0.24,
        duration="one_time",
        stress_dir="increase",
        stress_note=f"Sponsorship screening in {c.country} tests persistence and savings.",
        choices=[
            ("A", f"Target Licensed Multinational & Tech Sponsors in {c.city_name}", f"Focus Only on Licensed Big Sponsors for {c.city_name}", "decrease", f"Dramatically raises callback rate and cuts wasted months.", f"Dey boost interview callbacks well and save plenty months."),
            ("B", f"Invest in Local Language / Credential Recognition Prep", f"Put Small Money for Local Language & Certificate Review", "neutral", f"Opens wider {c.country} roles for a modest upfront fee.", f"Dey open more {c.country} jobs with small upfront cost."),
            ("C", f"Mass-Apply Blindly to Non-Sponsoring Local Firms", f"Send Blind CV to Small Firms Wey No Dey Sponsor", "increase", f"Burns {c.currency_code} runway with heavy rejection fatigue.", f"Dey chop {c.currency_code} runway with plenty rejection."),
        ],
    )

    # 12. Job-Hunter-Exclusive - Interim Shift / Freelance Gap
    add(
        suffix="12_job_hunter_interim_gap",
        title_en=f"{c.city_name} Interim Gig / Shift Dip Between Final Interviews",
        title_pg=f"{c.city_name} Side-Hustle Shift Drop Before Main Offer",
        desc_en=f"While waiting on final corporate interview rounds in {c.city_name}, interim gig or temp hours dip unexpectedly right as monthly rent approaches.",
        desc_pg=f"As you dey wait final interview feedback for {c.city_name}, side-hustle shift drop sharp just as monthly rent dey near.",
        category="employment_education",
        pathways=["job_hunter"],
        likelihood="common",
        severity="moderate",
        triggers=["month_4_to_10"],
        effect_type="one_time_expense",
        cost_status="estimate_range",
        min_frac=0.12,
        max_frac=0.26,
        duration="one_time",
        stress_dir="increase",
        stress_note="Unpredictable bridge income pressures job-hunter runway.",
        choices=[
            ("A", f"Add Second Verified Temp / Remote Freelance Channel", f"Add Second Legit Temp or Remote Hustle", "neutral", f"Keeps {c.city_name} rent covered smoothly.", f"Dey keep {c.city_name} rent covered without panic."),
            ("B", f"Tighten Spend & Focus 100% on Final-Round Case Study", f"Cut Extra Spend & Smash Final Interview Case Study", "decrease", f"Maximizes odds of landing a permanent salaried role.", f"Dey boost chance to land full-time job sharp-sharp."),
            ("C", f"Stack Exhausting Overnight Shifts Before Final Interview", f"Pack Heavy Night Shift Just Before Interview", "increase", f"Protects short-term cash at severe burnout risk.", f"Dey save small cash today but stress go high well."),
        ],
    )

    # 13. Relocating-With-Job-Exclusive - Probation & Tax Onboarding
    add(
        suffix="13_worker_probation_and_tax",
        title_en=f"{c.city_name} Probation Milestone & {c.tax_agency} Payroll Audit",
        title_pg=f"{c.city_name} Job Probation & {c.tax_agency} Payslip Check",
        desc_en=f"Clearing your initial probation window in {c.city_name} and confirming clean payroll registration with {c.tax_agency} locks in long-term permit stability.",
        desc_pg=f"Passing your probation for {c.city_name} and confirming say HR register your tax well with {c.tax_agency} dey lock your work stay down.",
        category="employment_education",
        pathways=["relocating_with_job"],
        likelihood="common",
        severity="moderate",
        triggers=["month_2_to_6"],
        effect_type="non_financial",
        cost_status="not_applicable",
        min_frac=None,
        max_frac=None,
        duration="one_time",
        stress_dir="decrease",
        stress_note="Passing probation cements Year-1 career security.",
        choices=[
            ("A", f"Confirm {c.tax_agency} Filing & Deliver 90-Day Probation Goals", f"Verify {c.tax_agency} Tax & Deliver 90-Day Targets", "decrease", f"Locks in permanent contract standing cleanly.", f"Dey lock permanent job standing smoothly."),
            ("B", f"Build Cross-Team Rapport & Local Workplace Mentors", f"Build Good Vibe With Colleagues & Local Mentors", "decrease", f"Smooths cultural adaptation inside {c.country} teams.", f"Dey make {c.country} office culture easy well."),
            ("C", f"Overwork Every Weekend Without Rest Days", f"Over-Grind Every Weekend Without Rest", "increase", f"Drives mid-year burnout unnecessarily.", f"Dey push burnout up without need."),
        ],
    )

    # 14. Relocating-With-Job-Exclusive - Statutory Employer Perk / Bonus
    add(
        suffix="14_worker_statutory_perk_bonus",
        title_en=f"{c.country} Employment Perk: {c.worker_perk}",
        title_pg=f"{c.country} Salary Bonus: {c.worker_perk}",
        desc_en=f"Settling into full-time employment in {c.city_name} unlocks real local benefits: {c.worker_perk} - giving your {c.currency_code} savings a welcome boost.",
        desc_pg=f"Your full-time job for {c.city_name} don unlock real benefit: {c.worker_perk} - better {c.currency_code} boost don enter account!",
        category="positive_opportunity",
        pathways=["relocating_with_job"],
        likelihood="conditional",
        severity="low",
        triggers=["month_5_to_11"],
        effect_type="one_time_income",
        cost_status="estimate_range",
        min_frac=0.30,
        max_frac=0.65,
        duration="one_time",
        stress_dir="decrease",
        stress_note=f"Local employment benefits in {c.country} accelerate Year-1 net worth.",
        choices=[
            ("A", f"Bank Full Bonus Into {c.currency_code} Emergency Reserve", f"Keep Full Bonus Inside {c.currency_code} Emergency Reserve", "decrease", f"Bulletproofs your relocation savings for Year 2.", f"Dey make your Year-2 savings strong well."),
            ("B", f"Split Bonus Between Savings & Family Trip/Support", f"Split Bonus Between Reserve & Family Support", "decrease", f"Balances joy with lasting financial discipline.", f"Dey balance family joy with smart savings."),
            ("C", f"Spend Entire Payout on Impulse Luxury Upgrade", f"Blow Full Bonus on Impulse Luxury Flex", "neutral", f"Brief excitement with zero added runway.", f"Quick flex, zero cushion added."),
        ],
    )

    # 15. Shared Positive Opportunity - Tax / Local Savings Dividend
    add(
        suffix="15_tax_reconciliation_or_rebate",
        title_en=f"{c.tax_agency} Year-1 Reconciliation / Local Rebate Credit",
        title_pg=f"{c.tax_agency} Tax Refund / Local Rebate Alert",
        desc_en=f"Submitting clean documentation to {c.tax_agency} (or claiming lawful newcomer allowances in {c.city_name}) returns a welcome {c.currency_code} credit late in Year 1.",
        desc_pg=f"As you file clean paper with {c.tax_agency} for {c.city_name}, legit {c.currency_code} refund or rebate don land inside your bank!",
        category="positive_opportunity",
        pathways=["student", "job_hunter", "relocating_with_job"],
        likelihood="conditional",
        severity="low",
        triggers=["month_7_to_12"],
        effect_type="one_time_income",
        cost_status="estimate_range",
        min_frac=0.14,
        max_frac=0.32,
        duration="one_time",
        stress_dir="decrease",
        stress_note=f"Mastering {c.country}'s financial portals pays real cash back.",
        choices=[
            ("A", f"File Clean Claim & Add Refund to Emergency Cushion", f"Submit Clean Claim & Add Refund to Emergency Buffer", "decrease", f"Strengthens your Month-12 finish smoothly.", f"Dey make your Month-12 finish strong well."),
            ("B", f"Use Rebate to Offset Upcoming Utilities & Transit", f"Use Refund Cover Coming Light & Transport Bills", "decrease", f"Eases recurring monthly living costs.", f"Dey cool monthly bills cleanly."),
            ("C", f"Ignore Official Portal Notices & Leave Credit Unclaimed", f"Bone Portal Alert & Leave Money Unclaimed", "neutral", f"Leaves lawful {c.currency_code} relief on the table.", f"Dey leave legit {c.currency_code} money on table."),
        ],
    )

    return scenarios, pidgin


WORLD_EXPANSION_SCENARIOS: Dict[str, List[ScenarioCandidate]] = {}
WORLD_EXPANSION_PIDGIN: Dict[str, Dict[str, Any]] = {}

for _country in WORLD_COUNTRIES:
    _sc_list, _pg_map = _build_country_bundle(_country)
    WORLD_EXPANSION_SCENARIOS[_country.id] = _sc_list
    WORLD_EXPANSION_PIDGIN.update(_pg_map)
