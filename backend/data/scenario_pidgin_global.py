from __future__ import annotations

from typing import Any, Dict

# Authentic Nigerian Pidgin translations for the 8 global expansion destinations (120 scenarios).
GLOBAL_EXPANSION_PIDGIN: Dict[str, Dict[str, Any]] = {
    'nl_ams_01_bsn_gemeente_registration': {
        'title': 'Gemeente Amsterdam BSN Registration & DigiD Queue Wahala & Move',
        'description': 'If you no get Burgerservicenummer (BSN) from Gemeente Amsterdam, Dutch banks, payroll, and DigiD remain locked. Finding an address that permits BRP registration na must.',
        'choices': {
            'A': {'label': 'Go book IN Amsterdam Expat Centre Fast-Track Slot', 'summary': 'Dey lock down BSN and residence biometrics in one coordinated visit.'},
            'B': {'label': 'Wait make Standard Gemeente Borough Appointment', 'summary': 'Dey delay Dutch IBAN and first payroll by several weeks.'},
            'C': {'label': 'Take Unregistered Sublet If you no get BRP Permission', 'summary': 'Dey block legal BSN registration and risks municipal fines.'},
        },
    },
    'nl_ams_02_mandatory_zorgverzekering': {
        'title': 'Mandatory Dutch Health Insurance (Zorgverzekering) Back-Billing Wahala & Move',
        'description': 'Under Dutch Zorgverzekeringswet, residents who work in the Netherlands gats buy basic Dutch health insurance within 4 months of arrival - billed retroactively to your registration date with a €385 annual Eigen Risico deductible.',
        'choices': {
            'A': {'label': 'Sign up Sharp-sharp & Go apply for Zorgtoeslag Allowance', 'summary': 'Dey block CAK penalty fines and offsets part of premiums if eligible.'},
            'B': {'label': 'Pick Higher Voluntary Deductible for Lower Premium', 'summary': 'Dey cut monthly outflow but raises risk if a hospital visit occurs.'},
            'C': {'label': 'Bone CAK Insurance Notice Until Month 4', 'summary': 'Dey trigger statutory CAK penalty fines on top of back-dated premiums.'},
        },
    },
    'nl_ams_03_housing_overbidding_randstad': {
        'title': 'Randstad Rental Shortage & 3x Gross Income Requirement Wahala & Move',
        'description': 'Private landlords in Amsterdam routinely dey ask for 3x–4x monthly gross income proof, forcing new Japa arrivals to compete for scarce rooms or commute from Almere, Zaandam, or Haarlem.',
        'choices': {
            'A': {'label': 'Widen Search to Almere / Zaandam on NS Rail Corridor', 'summary': 'Dey lock down legal BRP registration at noticeably lower rent.'},
            'B': {'label': 'Go use Verified Makelaar Relocation Agent', 'summary': 'Dey fast-track viewings at an upfront agency fee.'},
            'C': {'label': 'Renew Expensive Short-Chill Aparthotel Inside Ring A10', 'summary': 'Dey chop EUR reserve rapidly while searching.'},
        },
    },
    'nl_ams_04_ov_chipkaart_ns_commute': {
        'title': 'Second-Hand Omafiets Bike Purchase vs. NS Train Tap-In Wahala & Move',
        'description': 'Daily GVB tram and NS train fares add up sharp-sharp in Amsterdam, whereas buying a reliable second-hand Dutch bicycle with two heavy chain locks cuts local transit costs well-well.',
        'choices': {
            'A': {'label': 'Go buy Certified Second-Hand Bike + Dual ART-2 Locks', 'summary': 'Na so e go be: one-time purchase that trims daily tram fares all year.'},
            'B': {'label': 'Subscribe to Swapfiets Blue-Tire Monthly Bike (Sharp Move)', 'summary': 'Na so e go be: predictable monthly fee with free repairs included.'},
            'C': {'label': 'Depend Only on Daily GVB & Uber Rides', 'summary': 'Dey keep monthly mobility spending elevated.'},
        },
    },
    'nl_ams_05_dutch_winter_wind_rain': {
        'title': 'North Sea Crosswinds, Rain Gear & Vitamin D Slump Wahala & Move',
        'description': 'Sideways North Sea rain and 4:30 PM sunsets make cycling miserable without waterproof gear and can trigger winter fatigue for new Japa arrivals used to Lagos sunshine.',
        'choices': {
            'A': {'label': 'Put money for HEMA/Decathlon Waterproof Suit & Vitamin D', 'summary': 'Dey keep daily cycling dry and winter mood steady.'},
            'B': {'label': 'Move go Metro/Tram on Heavy Storm Days', 'summary': 'Dey protect comfort with moderate extra transit spend.'},
            'C': {'label': 'Manage Cold Rain in Light Lagos Jacket', 'summary': 'Dey trigger repeated colds and high winter stress.'},
        },
    },
    'nl_ams_06_municipal_water_waste_tax': {
        'title': 'Waternet & Gemeente Waste Tax Annual Assessment Wahala & Move',
        'description': 'Amsterdam tenants receive annual municipal waste (afvalstoffenheffing) and regional Waternet water-board tax bills - often surprising first-year new Japa arrivals.',
        'choices': {
            'A': {'label': 'Ask for Kwijtschelding Waiver or 10-Month Channel Debit', 'summary': 'Na so e go be: low-income students/hunters may qualify for remission or easy instalments.'},
            'B': {'label': 'Go pay Full Annual Tax Notice Sharp-sharp', 'summary': 'Dey clear obligation cleanly with a lump-sum cash hit.'},
            'C': {'label': 'Bone Blue Municipal Envelope Until Reminder', 'summary': 'Dey add statutory collection fees and stress.'},
        },
    },
    'nl_ams_07_nigerian_diaspora_zuidoost': {
        'title': 'Amsterdam Zuidoost Community & Bijlmer Market Connection Wahala & Move',
        'description': 'For ground: Discovering African grocers and Nigerian diaspora meetups around Amsterdam Zuidoost (Bijlmer) brings home-cooked food, mentorship, and strong emotional grounding.',
        'choices': {
            'A': {'label': 'Batch-Market-run Plantain & Spices in Zuidoost + Enter Meetup', 'summary': 'Dey cut loneliness and keeps home-cooking affordable.'},
            'B': {'label': 'Stick to Local Lidl & Online Diaspora Groups (Sharp Move)', 'summary': 'Dey save transit time with lighter social relief.'},
            'C': {'label': 'Isolate at Home Working Long Hours (Sharp Move)', 'summary': 'Dey save cash today but deepens homesickness.'},
        },
    },
    'nl_ams_08_black_tax_remittance_eur': {
        'title': 'Family Remittance Ask for Back to Lagos',
        'description': 'For ground: Relatives back home assume earning in Euros means endless surplus and request urgent support for a medical or school bill in Lagos.',
        'choices': {
            'A': {'label': 'Wire a Fixed, Budgeted Amount via Low-Fee FX Transfer', 'summary': 'Dey help family transparently while protecting your EUR rent buffer.'},
            'B': {'label': 'Wire Full Requested Amount Sharp-sharp', 'summary': 'Na so e go be: relieves family guilt briefly but squeezes your Amsterdam runway.'},
            'C': {'label': 'Break down Your European Fixed Costs & Hold on Until Stabilized', 'summary': 'Dey protect cashflow while carrying temporary emotional tension.'},
        },
    },
    'nl_ams_09_student_16hr_twv_cap': {
        'title': 'Non-EU Student 16-Hour/Week Limit & Employer TWV Permit',
        'description': 'Non-EU students in the Netherlands fit work at most 16 hours per week during term - and employers must first secure a UWV work permit (TWV), causing many cafes to turn away non-EU applicants.',
        'choices': {
            'A': {'label': 'Face University TA Roles & Delivery Platforms Familiar With TWV', 'summary': 'Dey keep student visa 100% compliant while unlocking steady income.'},
            'B': {'label': 'Go register as Freelance ZZP Student (No TWV Required)', 'summary': 'Opens flexible projects while wey dey ask for clean BTW/tax filing.'},
            'C': {'label': 'Hustle Cash Shifts Above 16 Hours/Week', 'summary': 'Fit bring severe IND residence-permit cancellation.'},
        },
    },
    'nl_ams_10_student_tuition_ind_bsa': {
        'title': 'University Institutional Tuition Instalment & MoMi 50% Credit Rule Wahala & Move',
        'description': 'Under Dutch Modern Migration Policy (MoMi), non-EU students gats pass at least 50% of annual ECTS credits to retain their IND study permit - just as the next tuition instalment falls due.',
        'choices': {
            'A': {'label': 'Clear Tuition Instalment on Plan & Prioritize Core Exams', 'summary': 'Dey protect both IND MoMi compliance and academic standing.'},
            'B': {'label': 'Go book Student Counsellor & Spread Fee via Channel Debit', 'summary': 'Dey balance cash pressure and safeguards study progress.'},
            'C': {'label': 'Cut Study Hours for Extra Gig Hustle Before Exams', 'summary': 'Fit bring failing the 50% ECTS MoMi threshold.'},
        },
    },
    'nl_ams_11_job_hunter_zoekjaar_sponsor_filter': {
        'title': 'IND Recognised Sponsor Sort During Amsterdam Job Hunt',
        'description': 'Plenty Dutch SMEs decline non-EU applicants because they are not on the IND Public Go register of Recognised Sponsors - narrowing your search to registered multinationals and scale-ups.',
        'choices': {
            'A': {'label': 'Sort Applications Exclusively to IND Recognised Sponsors', 'summary': 'Dey save months of dead-end interviews and lifts callback quality.'},
            'B': {'label': 'Put money for Dutch A2 Language Evening Class + Tech Meetups', 'summary': 'Na so e go be: expands eligible Amsterdam roles at a modest upfront fee.'},
            'C': {'label': 'Mass-Go apply to Unregistered Local Firms', 'summary': 'Dey chop runway with high rejection fatigue.'},
        },
    },
    'nl_ams_12_job_hunter_dutch_contract_gap': {
        'title': 'Temporary Agency (Uitzendbureau) Phase A Contract Fluctuations Wahala & Move',
        'description': 'As hunting for a permanent skilled role in Amsterdam, your interim uitzendbureau agency shifts dip for two weeks during Dutch school holidays.',
        'choices': {
            'A': {'label': 'Go register With Second Logistics/Hospitality Uitzendbureau', 'summary': 'Dey balance interim weekly earnings until full-time offer lands.'},
            'B': {'label': 'Go use Quiet Week for Intensive Technical Interview Prep', 'summary': 'Dey protect focus for permanent Kennismigrant interviews.'},
            'C': {'label': 'Collect Overworked Night-Shift Double Bookings', 'summary': 'Dey protect cashflow at heavy burnout cost.'},
        },
    },
    'nl_ams_13_worker_30_percent_ruling_grant': {
        'title': 'Sharp Win: Belastingdienst Expat 30% Tax Ruling Approved!',
        'description': "Your Dutch employer's joint application to the Belastingdienst for the Dutch expat tax facility (30% ruling) don approve - boosting your monthly net EUR take-home pay well-well.",
        'choices': {
            'A': {'label': 'Channel Full Tax Windfall Into EUR Emergency Reserve', 'summary': 'Dey build strong multi-month survival cushion sharp-sharp.'},
            'B': {'label': 'Share Gains Between Reserve & Lagos Family Support', 'summary': 'Dey balance personal security with family goodwill.'},
            'C': {'label': 'Step up Sharp-sharp to Central Canal-Ring Apartment', 'summary': 'Na so e go be: consumes tax benefit in higher fixed rent.'},
        },
    },
    'nl_ams_14_worker_kennismigrant_probation': {
        'title': 'Kennismigrant 2-Month Proeftijd Probation & Vakantiegeld Bonus Wahala & Move',
        'description': "For ground: Clearing your Dutch contract's statutory probation (proeftijd) locks in your Highly Skilled Migrant status - and qualifies you for the customary May 8% holiday allowance (vakantiegeld).",
        'choices': {
            'A': {'label': 'Keep Vakantiegeld Straight Into Relocation Buffer', 'summary': 'Dey make strong financial resilience for the rest of Year 1.'},
            'B': {'label': 'Go use Bonus for Channel Flight Home or Family Support', 'summary': 'Dey lift morale well-well while keeping monthly budget intact.'},
            'C': {'label': 'Flex Bonus on Unplanned Luxury Shopping', 'summary': 'Na so e go be: short-term joy with zero lasting runway cushion.'},
        },
    },
    'nl_ams_15_ns_dal_voordeel_and_toeslagen': {
        'title': 'NS Off-Peak Discount & Belastingdienst Toeslagen Check',
        'description': 'For ground: Checking your Dutch tax portal uncovers eligible healthcare allowance (Zorgtoeslag) or employer NS Business Card reimbursement, giving your budget a clean boost.',
        'choices': {
            'A': {'label': 'Submit DigiD Allowance & NS Reimbursement Collect Cleanly', 'summary': 'Dey recover legitimate EUR relief into your bank balance.'},
            'B': {'label': 'Wait make Year-End Annual Tax Return Only', 'summary': 'Na so e go be: simpler admin but delays cash recovery.'},
            'C': {'label': 'No do DigiD Portal Setup Altogether', 'summary': 'Dey leave lawful Dutch allowances unclaimed.'},
        },
    },
    'fr_par_01_anef_vlsts_validation': {
        'title': 'ANEF VLS-TS Visa Validation & OFII Tax Stamp Wahala & Move',
        'description': 'Every single long-stay visa holder in France gats validate their VLS-TS online via the ANEF portal within 3 months of arrival and purchase the statutory timbre fiscal tax stamp.',
        'choices': {
            'A': {'label': 'Confirm Sharp-sharp on ANEF & Go pay Electronic Timbre Fiscal', 'summary': 'Dey lock down legal residency and unlocks Ameli/CAF applications.'},
            'B': {'label': 'Go book Campus / Prefecture Support Desk Assistance', 'summary': 'Dey avoid French form mistakes with minor scheduling wait.'},
            'C': {'label': 'Postpone Validation Past Month 3', 'summary': 'Dey trigger irregular-stay penalties and severe stress.'},
        },
    },
    'fr_par_02_garant_visale_housing_hurdle': {
        'title': "Parisian 'Dossier de Location' & French Guarantor Requirement Wahala & Move",
        'description': "Paris landlords rarely accept foreign bank statements without a France-based guarantor (Garant) or Action Logement's free Visale guarantee - pushing new Japa arrivals toward paid guarantor services or outer-zone studios.",
        'choices': {
            'A': {'label': 'Go apply for Free Action Logement Visale Guarantee', 'summary': 'Replaces a French guarantor at €0 fee for eligible new Japa arrivals.'},
            'B': {'label': 'Go pay Commercial Guarantor Service (Garantme / Smartgarant)', 'summary': 'Dey open private Paris apartments faster for an upfront fee.'},
            'C': {'label': 'Chill in Rolling Short-Term Airbnb As Searching', 'summary': 'Dey chop through EUR runway rapidly.'},
        },
    },
    'fr_par_03_caf_apl_housing_aid': {
        'title': 'Sharp Win: CAF Housing Allowance (APL / ALS) Approved!',
        'description': "For ground: France's Caisse d'Allocations Familiales (CAF) approves your housing aid application for your legal Paris lease - crediting recurring monthly rent relief directly to your French RIB account.",
        'choices': {
            'A': {'label': 'Hold CAF Credit Strictly Dedicated to Take Reserve', 'summary': 'Na so e go be: locks in lower effective Paris housing burn for 6 months.'},
            'B': {'label': 'Go use CAF Relief to Step up Groceries & Warm Winter Food', 'summary': 'Na so e go be: improves wellbeing and nutrition while staying balanced.'},
            'C': {'label': 'No do Quarterly CAF Income Declaration Updates', 'summary': 'Fit bring overpayment clawbacks from CAF later.'},
        },
    },
    'fr_par_04_ameli_carte_vitale_wait': {
        'title': 'Ameli Social Security Number & Out-of-Pocket Clinic Waka go',
        'description': 'As you dey wait months for your permanent Carte Vitale to arrive from Assurance Maladie (Ameli), a winter doctor visit and pharmacy prescription dey ask for upfront payment and paper feuilles de soins.',
        'choices': {
            'A': {'label': 'Go pay Sector-1 Doctor & Mail Feuille de Soins to CPAM', 'summary': 'Na so e go be: ensures lawful 70% reimbursement once Carte Vitale activates.'},
            'B': {'label': 'Go use University / Public Municipal Health Centre', 'summary': 'Dey keep upfront medical costs minimal.'},
            'C': {'label': 'Waka go Private Sector-2 Clinic If you no get Mutuelle', 'summary': 'Na so e go be: higher out-of-pocket fees with limited reimbursement.'},
        },
    },
    'fr_par_05_ratp_strike_navigo_commute': {
        'title': 'Île-de-France Metro/RER Strike Week (Grève) Wahala & Move',
        'description': "For ground: A major RATP/SNCF transit strike disrupts RER and Metro lines across Paris, forcing you to juggle Vélib' bikes, long walks, or surge-priced VTC rides to avoid missing work or lectures.",
        'choices': {
            'A': {'label': "Pick Vélib' Bike Pass & Drop 45 Minutes Early", 'summary': 'Dey keep transit costs tiny with mild physical fatigue.'},
            'B': {'label': 'Yarn well for Remote Hustle / Online Lecture Access', 'summary': 'Dey avoid commute chaos completely.'},
            'C': {'label': 'Go book Surge-Priced Uber/Bolt Across Paris All Week', 'summary': 'Dey protect punctuality at steep daily EUR drain.'},
        },
    },
    'fr_par_06_edf_winter_electric_heating': {
        'title': 'Parisian Studio Electric Radiator (Grille-Pain) Winter Spike Wahala & Move',
        'description': 'For ground: Older Haussmann-era studios in Paris often have poor insulation and electric convector heaters, triggering a sharp winter EDF electricity bill adjustment.',
        'choices': {
            'A': {'label': 'Put Door Draft Stoppers & Plan Off-Peak Heating', 'summary': 'Dey cut winter EDF kWh usage without freezing.'},
            'B': {'label': 'Go pay EDF Regularization Over 3 Monthly Instalments', 'summary': 'Dey balance cash impact across winter.'},
            'C': {'label': 'Leave Electric Radiators 24/7 at 23°C', 'summary': 'Na so e go be: leads to a painful spring EDF catch-up bill.'},
        },
    },
    'fr_par_07_chateau_rouge_diaspora_market': {
        'title': 'Château Rouge African Market & Nigerian Community Boost Wahala & Move',
        'description': 'For ground: A Saturday trip to Château Rouge (18th Arrondissement) for garri, egusi, yam, and warm Nigerian fellowship lifts your spirits after weeks of French administrative paperwork.',
        'choices': {
            'A': {'label': 'Pack Weekly Nigerian Meal-Prep With Friends', 'summary': 'Dey save restaurant spend and lowers stress well-well.'},
            'B': {'label': 'Pick Essentials & Return to Study/Hustle', 'summary': 'Na so e go be: balanced comfort with tight budget control.'},
            'C': {'label': 'No do Community & Chop Expensive Bistro Takeout', 'summary': 'Dey drain EUR faster while keeping isolation high.'},
        },
    },
    'fr_par_08_french_language_admin_barrier': {
        'title': 'French-Only Prefecture & Keep Correspondence Friction',
        'description': 'Your French bank and prefecture send registered letters (lettre recommandée) entirely in formal French - wey dey ask for certified translations or rapid French-language upskilling.',
        'choices': {
            'A': {'label': 'Sign up in Subsidized Mairie de Paris Evening French Course', 'summary': 'Dey build long-term independence at minimal municipal cost.'},
            'B': {'label': 'Go pay Sworn Translator (Traducteur Assermenté) for Key Docs', 'summary': 'Dey clear urgent prefecture files cleanly.'},
            'C': {'label': 'Bone Registered Mail Notices Until Account Restricted', 'summary': 'Na so e go be: causes avoidable banking freezes and panic.'},
        },
    },
    'fr_par_09_student_cvec_and_crous_meals': {
        'title': 'Annual CVEC Student Levy & CROUS €3.30 Campus Meals Wahala & Move',
        'description': 'Enrolling at a French university dey ask for paying the annual CVEC student-life contribution (~€103) - which unlocks subsidized €3.30 CROUS hot lunches across Paris campuses.',
        'choices': {
            'A': {'label': 'Go pay CVEC Early & Turn on Izly Card for €3.30 CROUS Meals', 'summary': 'Dey keep daily student lunches affordable and nutritious.'},
            'B': {'label': 'Go pay CVEC & Batch-Pack Groceries at Home', 'summary': 'Na so e go be: steady savings with more evening prep time.'},
            'C': {'label': 'No do CROUS & Go buy €14 Paris Café Lunches', 'summary': 'Na so e go be: quickly erodes student EUR reserves.'},
        },
    },
    'fr_par_10_student_964hr_cap_and_stage': {
        'title': 'French Student 964-Hour/Year Limit & Paid Internship (Stage) Wahala & Move',
        'description': 'For ground: French student visas permit up to 964 hours/year of part-time work - and mandatory internships longer than 2 months carry a statutory minimum monthly gratification (~€600+).',
        'choices': {
            'A': {'label': 'Secure Paid Corporate Stage With 50% Navigo Reimbursement (Sharp Move)', 'summary': 'Dey add lawful income and French work experience.'},
            'B': {'label': 'Hold Flexible Campus/Tutoring Hours Below 964h Limit', 'summary': 'Dey protect dissertation grades with steady earnings.'},
            'C': {'label': 'Collect Unpaid Informal Shifts Outside Convention de Stage', 'summary': 'Fit bring visa breach and underpayment.'},
        },
    },
    'fr_par_11_job_hunter_cdi_vs_cdd_filter': {
        'title': 'French CDI vs. CDD Hiring Wall & B2 French Interview Test Wahala & Move',
        'description': 'For ground: Permanent French CDI contracts come with strong worker protections, making employers cautious - especially when work authorization change-of-status or B2 French fluency is required.',
        'choices': {
            'A': {'label': 'Face Station F Startups & English-First Tech Multinationals', 'summary': 'Na so e go be: dramatically improves interview-to-offer conversion.'},
            'B': {'label': 'Collect TCF/DELF B2 Prep As Working Short CDD Missions', 'summary': 'Na so e go be: bridges income while upgrading French credentials.'},
            'C': {'label': 'Go apply Only to Traditional French-Only Corporate Roles', 'summary': 'Dey stretch jobless runway burn unnecessarily.'},
        },
    },
    'fr_par_12_job_hunter_auto_entrepreneur_bridge': {
        'title': 'Interim Freelance & Delivery Shift Income Dip in August Wahala & Move',
        'description': 'Paris slows well-well in August as corporate hiring managers leave on annual congés payés holidays - stalling final interview rounds for 3 weeks.',
        'choices': {
            'A': {'label': 'Pick August Hospitality/Tourism Event Shifts', 'summary': 'Na so e go be: bridges August rent while hiring managers return in September.'},
            'B': {'label': 'Cut down Non-Essential Flex & Refine Portfolio for La Rentrée', 'summary': 'Na so e go be: positions you first in line for September hiring surge.'},
            'C': {'label': 'Waste Savings on Paid CV Agencies', 'summary': 'Dey drain cash without speeding up French August holidays.'},
        },
    },
    'fr_par_13_worker_passeport_talent_periode_essai': {
        'title': "Cadre 4-Month Période d'Essai & 50% Navigo + Tickets Restaurant Wahala & Move",
        'description': 'For ground: In France, employers legally reimburse 50% of your monthly Navigo transit pass and often provide subsidized Tickets Restaurant meal vouchers - softening Paris living costs during probation.',
        'choices': {
            'A': {'label': 'Drop Navigo Receipt to HR & Go use Swile Meal Card for Groceries', 'summary': 'Dey collect every lawful EUR of employer commuter and food subsidy.'},
            'B': {'label': 'Collect Navigo 50% Only & Bring Home-Cooked Lunch', 'summary': 'Dey keep budget steady with lighter admin.'},
            'C': {'label': 'No remember to Drop Monthly Transit Proof to Payroll', 'summary': 'Dey leave guaranteed employer transit money on the table.'},
        },
    },
    'fr_par_14_worker_prelevement_a_la_source': {
        'title': 'Default Neutral Tax Rate (Taux Neutre) on First Paris Payslips Wahala & Move',
        'description': 'Before your French tax ID (Numéro Fiscal) don come out by impots.gouv.fr, payroll withholds at the default single-earner taux neutre - temporarily trimming your early net pay.',
        'choices': {
            'A': {'label': 'Ask for Numéro Fiscal at Local SIP Tax Office Early', 'summary': 'Na so e go be: corrects withholding rate promptly and speeds up refund.'},
            'B': {'label': 'Wait make Annual Spring Tax Declaration Reconciliation', 'summary': 'Na so e go be: simple, though excess tax sits with the treasury until next year.'},
            'C': {'label': 'Enter red for French Current Account If you no get Decouvert Limit', 'summary': 'Dey trigger steep French bank agios overdraft charges.'},
        },
    },
    'fr_par_15_paris_tax_refund_prime_activite': {
        'title': 'Employer Intéressement Profit-Sharing / Annual Tax Adjustment Wahala & Move',
        'description': 'For ground: After filing your first French tax return or clearing company milestones, a lawful tax credit or small bonus lands in your French bank account.',
        'choices': {
            'A': {'label': 'Keep Windfall in Tax-Free Livret A Savings Buffer', 'summary': 'Dey build safe French emergency savings cleanly.'},
            'B': {'label': 'Wire Portion Home to Lagos & Hold Rest as Cushion', 'summary': 'Dey support family without sacrificing stability.'},
            'C': {'label': 'Flex Entire Credit on Weekend Eurostar Trip', 'summary': 'Na so e go be: fun memory, zero buffer added.'},
        },
    },
    'fi_hel_01_dvv_henkilotunnus_setup': {
        'title': 'DVV Personal Identity Code (Henkilötunnus) & Strong Keep ID',
        'description': 'In Finland, nearly every digital service - from Vero tax cards to Kela and lease signing - dey ask for Finnish strong banking credentials (Tunnistautuminen), which depend on DVV registration and a Police ID card.',
        'choices': {
            'A': {'label': 'Go book International House Helsinki One-Stop Waka go + Police ID', 'summary': 'Dey open DVV, Vero tax card, and Finnish strong bank ID fastest.'},
            'B': {'label': 'Go use Foreign Fintech Card As Waiting Months for Local Keep', 'summary': 'Na so e go be: works for groceries but delays local strong authentication.'},
            'C': {'label': 'Postpone DVV Municipality Registration', 'summary': 'Dey block municipal healthcare and Kela access.'},
        },
    },
    'fi_hel_02_arctic_winter_gear_subzero': {
        'title': 'Sub-Zero -18°C Helsinki Winter & Ice-Grip Boots Wahala & Move',
        'description': "Helsinki's icy coastal wind and -15°C to -20°C cold snaps dey ask for thermal merino layers, insulated parka, and slip-resistant winter boots - light coats from Lagos no go survive a single tram wait.",
        'choices': {
            'A': {'label': 'Market-run UFF / Fida Second-Hand Parka + New Ice-Grip Boots', 'summary': 'Dey keep you warm and safe at half retail price.'},
            'B': {'label': 'Go buy Brand-New Nordic Thermal Kit at Kamppi Mall', 'summary': 'Top warmth sharp-sharp with a steeper EUR hit.'},
            'C': {'label': 'Layer Light Hoodies & Sneakers on Icy Streets (Sharp Move)', 'summary': 'Na so e go be: high risk of frostbite, slips, and winter illness.'},
        },
    },
    'fi_hel_03_vero_tax_card_60_percent': {
        'title': 'Missing Vero Tax Card (Verokortti) 60% Withholding Warning Wahala & Move',
        'description': 'If your Finnish employer no collect your Vero tax card (verokortti) before your first payroll run, Finnish law mandates a steep 60% tax withholding until corrected.',
        'choices': {
            'A': {'label': 'Request Progressive Verokortti via OmaVero / Tax Office Early', 'summary': 'Na so e go be: ensures fair progressive tax withholding from Paycheck #1.'},
            'B': {'label': 'Fix Tax Card After First Payslip & Wait make Adjustment', 'summary': 'Na so e go be: temporary cash squeeze until refund clears.'},
            'C': {'label': 'Bone Payroll HR Email About Verokortti', 'summary': 'Dey trigger full 60% emergency withholding.'},
        },
    },
    'fi_hel_04_kaamos_polar_darkness_mood': {
        'title': "November–January 'Kaamos' Darkness (5 Hours of Daylight) Wahala & Move",
        'description': 'With sunrise near 9:20 AM and sunset by 3:15 PM in December, seasonal darkness and quiet Finnish social norms hit Nigerian new Japa arrivals hard without proactive routine.',
        'choices': {
            'A': {'label': 'Buy SAD Daylight Lamp, Vitamin D & Weekly Building Sauna', 'summary': 'Na so e go be: proven Nordic ritual that lifts mood and sleep quality.'},
            'B': {'label': 'Enter Helsinki Nigerian & International Community Meetups', 'summary': 'Na so e go be: warm social connection beats winter isolation.'},
            'C': {'label': 'Chill Indoors Alone Scrolling Lagos Social Media', 'summary': 'Na so e go be: deepens winter burnout and stress.'},
        },
    },
    'fi_hel_05_hsl_zone_ticket_inspection': {
        'title': 'HSL AB vs. ABC Commuter Zone & €100 Inspection Fine Wahala & Move',
        'description': "For ground: Helsinki's HSL transit network uses open honor-system boarding - crossing from Zone B into Zone C (Vantaa/Airport) on an AB ticket triggers an automatic €100 penalty fare if inspected.",
        'choices': {
            'A': {'label': 'Fix Auto-Renew HSL App Season Ticket With Zone Alerts', 'summary': 'Dey avoid €100 penalty fares and lowers per-ride cost.'},
            'B': {'label': 'Go buy Extension Ticket on HSL App Whenever Crossing to Zone C', 'summary': 'Go pay-as-you-go discipline keeps fares accurate.'},
            'C': {'label': 'Ride If you no get Checking Zone Boundary', 'summary': 'Fit bring immediate €100 HSL inspection fine.'},
        },
    },
    'fi_hel_06_hoas_housing_and_sauna_fees': {
        'title': 'Apartment Electricity Spot-Price Spike & Mandatory Home Insurance Wahala & Move',
        'description': 'Nearly every Finnish landlord dey ask for proof of home insurance (kotivakuutus) before handing over keys, and cold-snap electricity spot prices fit shoot up sharp.',
        'choices': {
            'A': {'label': 'Fix Fixed-Price Electricity + Basic Annual Kotivakuutus', 'summary': 'Dey protect against winter kWh spikes and lease breach.'},
            'B': {'label': 'Hold Spot Electricity & Shift Laundry to Night Off-Peak', 'summary': 'Na so e go be: lower average bill if closely monitored.'},
            'C': {'label': 'No do Home Insurance Until Landlord Audits', 'summary': 'Fit bring lease violation and full liability for water damage.'},
        },
    },
    'fi_hel_07_finnish_language_workplace_wall': {
        'title': 'Finnish Language (Suomi) Barrier Outside Tech Hubs Wahala & Move',
        'description': 'Even though nearly everyone in Helsinki speaks fluent English, customer-facing jobs, healthcare notices, and municipal letters frequently dey ask for basic Finnish.',
        'choices': {
            'A': {'label': 'Sign up in Affordable Työväenopisto Finnish A1 Course', 'summary': 'Dey build confidence and opens local social circles.'},
            'B': {'label': 'Sharpen Free Online Yle Kielikoulu Daily', 'summary': 'Na so e go be: zero cash cost with steady progress.'},
            'C': {'label': 'Dodge Finnish Completely in Year 1', 'summary': 'Na so e go be: limits local career mobility and social integration.'},
        },
    },
    'fi_hel_08_hakaniemi_african_groceries': {
        'title': 'Hakaniemi & Itäkeskus African Stores + Family Call Wahala & Move',
        'description': 'For ground: Stocking up on plantain, yam flour, and spices in Itäkeskus/Hakaniemi and cooking Sunday jollof with fellow Nigerians in Espoo restores warmth during chilly weekends.',
        'choices': {
            'A': {'label': 'Leave Potluck Jollof Evening & Share Grocery Cost', 'summary': 'Na so e go be: big morale lift at very low per-person spend.'},
            'B': {'label': 'Go buy Monthly Spices & Meal-Prep Solo', 'summary': 'Dey keep food spend disciplined.'},
            'C': {'label': 'Request Expensive Wolt Deliveries All Month', 'summary': 'Low-key drains EUR budget.'},
        },
    },
    'fi_hel_09_student_fshs_healthcare_and_hoas': {
        'title': 'FSHS (YTHS) Student Healthcare Fee & 45% HSL Student Discount Wahala & Move',
        'description': 'For ground: Degree students in Finland pay the statutory Kela FSHS healthcare fee (~€36/semester) and unlock a 45% student discount on HSL public transit and €2.95 Kela-subsidized Unicafe lunches.',
        'choices': {
            'A': {'label': 'Go pay Kela FSHS Fee on Time & Turn on Student HSL + Unicafe', 'summary': 'Dey open huge student discounts across Helsinki.'},
            'B': {'label': 'Go pay FSHS Fee & Pack All Meals in HOAS Shared Kitchen', 'summary': 'Na so e go be: lowers food spend with extra cooking time.'},
            'C': {'label': 'No meet Kela FSHS Deadline & Go pay Late Reminder Fee', 'summary': 'Na so e go be: avoidable admin penalty and stress.'},
        },
    },
    'fi_hel_10_student_30hr_cap_and_tuition': {
        'title': 'Non-EU Tuition Scholarship Cross-check & 30-Hour/Week Average Hustle Limit',
        'description': 'Finland allows non-EU students up to an average of 30 hours/week of work - but keeping your university tuition waiver dey ask for completing 55–60 ECTS credits per academic year.',
        'choices': {
            'A': {'label': 'Limit Part-Time Shifts During Exam Months to Protect 55 ECTS', 'summary': 'Na so e go be: safeguards multi-thousand-euro tuition waiver.'},
            'B': {'label': 'Collect Paid University Research Assistantship', 'summary': 'Na so e go be: aligns income directly with degree credits.'},
            'C': {'label': 'Hustle Heavy Cleaning/Courier Shifts Every single Week & No meet Deadlines', 'summary': 'Na so e go be: endangers scholarship renewal and Migri extension.'},
        },
    },
    'fi_hel_11_job_hunter_hidden_job_market': {
        'title': "Finland's Hidden Job Market & TE-Palvelut Employment Support Wahala & Move",
        'description': 'Plenty Finnish roles dey fill through referrals rather than public ads, and non-Finnish speakers face tough competition - making Maria 01 tech networking and Helsinki Employment Services essential.',
        'choices': {
            'A': {'label': 'Go register With Helsinki Employment Services & Network at Maria 01', 'summary': 'Na so e go be: opens free coaching, Finnish classes, and startup referrals.'},
            'B': {'label': 'Collect Part-Time Logistics/Warehouse Shifts As Applying', 'summary': 'Dey protect EUR bankroll during longer search.'},
            'C': {'label': 'Go apply Silently Online If you no get Local Referrals', 'summary': 'Na so e go be: prolongs jobless burn in expensive Helsinki.'},
        },
    },
    'fi_hel_12_job_hunter_migri_income_threshold': {
        'title': 'Migri Permit Renewal Income Threshold Pressure Wahala & Move',
        'description': "Renewing a Finnish work or job-seeker residence permit dey ask for meeting Migri's strict monthly income or savings threshold - pushing you to lock in a formal contract before renewal.",
        'choices': {
            'A': {'label': 'Pack Enter Finland Renewal Dossier & Secure Formal Hours', 'summary': 'Dey keep permit renewal smooth and compliant.'},
            'B': {'label': 'Go book Legal/Union Contract Check Before Signing Offer', 'summary': 'Na so e go be: verifies salary meets Finnish collective agreement (TES) rules.'},
            'C': {'label': 'Postpone Enter Finland Filing Until Last Week', 'summary': 'Fit bring permit processing gaps and high anxiety.'},
        },
    },
    'fi_hel_13_worker_koeaika_probation_and_union': {
        'title': 'Finnish 6-Month Probation (Koeaika) & YTK / Trade Union Sponsor',
        'description': 'For ground: During your 6-month Finnish probation (koeaika), colleagues advise joining an unemployment fund (kassa / YTK) early so you qualify for earnings-related security if layoffs ever hit.',
        'choices': {
            'A': {'label': 'Enter YTK / Industry Trade Union & Turn on Edenred Lunch Benefit', 'summary': 'Dey lock down Finnish safety net and lowers weekday food costs.'},
            'B': {'label': 'Face Probation Deliverables & Hold on Union Signup', 'summary': 'Dey save small annual fee now.'},
            'C': {'label': 'Over-hustle If you no get Taking Finnish Statutory Rest Days', 'summary': 'Na so e go be: raises winter burnout risk unnecessarily.'},
        },
    },
    'fi_hel_14_worker_lomaraha_holiday_bonus': {
        'title': 'Employer Lunch/Sports Benefit & Finnish Lomaraha Holiday Bonus Wahala & Move',
        'description': 'For ground: Under your Finnish collective agreement (TES), you receive a summer holiday bonus (lomaraha) plus tax-advantaged ePassi lunch and wellness credits.',
        'choices': {
            'A': {'label': 'Hold Lomaraha Into EUR Reserve & Go use ePassi for Gym/Lunch', 'summary': 'Dey boost both savings and physical wellbeing.'},
            'B': {'label': 'Wire Half to Family in Nigeria & Keep Half', 'summary': 'Dey balance home obligations with local security.'},
            'C': {'label': 'Flex Entire Bonus on Summer Europe Flights', 'summary': 'Na so e go be: memorable trip, zero added financial buffer.'},
        },
    },
    'fi_hel_15_vero_tax_refund_and_pantti': {
        'title': 'OmaVero Commuting Deduction & Tax Refund Credit Wahala & Move',
        'description': 'For ground: Submitting your annual Vero pre-completed tax return with lawful commuting and home-office deductions triggers a clean EUR tax refund.',
        'choices': {
            'A': {'label': 'Submit Deductions in OmaVero & Hold Refund in Buffer', 'summary': 'Dey make strong Year-1 finish smoothly.'},
            'B': {'label': "Go use Refund to Go buy Next Winter's Heating/Gear Cushion", 'summary': 'Na so e go be: prepares ahead for Nordic winter.'},
            'C': {'label': 'Bone Pre-Completed Return & No meet Deductions', 'summary': 'Dey leave lawful deductions unclaimed.'},
        },
    },
    'qa_doh_01_qid_medical_fingerprints': {
        'title': 'Qatar ID (QID) Medical Commission, Fingerprints & Metrash2 Setup Wahala & Move',
        'description': 'Before your Qatar ID (QID) don come out via Medical Commission blood tests, MOI fingerprinting, and Metrash2 registration, you no fit open a standard local bank account or sign a personal Kahramaa utility lease.',
        'choices': {
            'A': {'label': 'Finish Medical Commission & Fingerprints in Week 1', 'summary': 'Dey fast-track QID card issuance and QNB/CBQ bank onboarding.'},
            'B': {'label': 'Wait make Sponsor PRO Batch Plan', 'summary': 'Na so e go be: zero personal hassle, slightly slower bank activation.'},
            'C': {'label': 'No meet Medical Appointment Window', 'summary': 'Dey delay residency permit and risks overstay fines.'},
        },
    },
    'qa_doh_02_postdated_rent_cheques': {
        'title': 'Doha 12 Post-Dated Take Cheques & Kahramaa Security Deposit',
        'description': 'Plenty Doha landlords dey ask for 12 post-dated Qatari bank cheques plus a refundable Kahramaa electricity/water security deposit (typically QR 2,000 for apartments).',
        'choices': {
            'A': {'label': 'Pick Bills-Included Shared Flat in Al Sadd / Bin Mahmoud', 'summary': 'Dey avoid personal Kahramaa deposit and cheque-book hurdles.'},
            'B': {'label': 'Go pay Refundable Kahramaa Deposit & Sign Standard Lease', 'summary': 'Dey lock down private apartment with refundable escrow.'},
            'C': {'label': 'Write Post-Dated Cheque If you no get Buffer in Account', 'summary': 'Na so e go be: bounced cheques carry severe legal penalties in Qatar.'},
        },
    },
    'qa_doh_03_hamad_health_card': {
        'title': 'Hamad Medical Corporation (HMC) Resident Health Card Wahala & Move',
        'description': "For ground: Applying for Qatar's PHCC/Hamad Resident Health Card costs just QR 100/year and gives QID holders heavily subsidized access to public clinics and emergency care.",
        'choices': {
            'A': {'label': 'Go register at Nearest PHCC Health Centre for QR 100 Card', 'summary': 'Dey open subsidized public healthcare across Doha.'},
            'B': {'label': 'Depend Only on Private Clinic Cash Visits', 'summary': 'Na so e go be: much higher out-of-pocket bills if you fall ill.'},
            'C': {'label': 'Postpone Health Card Until Emergency Strikes', 'summary': 'Na so e go be: creates avoidable clinic fees and stress.'},
        },
    },
    'qa_doh_04_summer_45c_ac_and_taxi_surge': {
        'title': '45°C Doha Summer Heatwave, Cooling Bills & Karwa/Uber Reliance Wahala & Move',
        'description': 'For ground: From June to September, daytime temperatures in Doha exceed 44°C with high humidity - making even 10-minute walks tough and pushing up AC electricity and ride-hailing spend.',
        'choices': {
            'A': {'label': 'Go use Air-Conditioned Doha Metro + Free Metrolink Feeder Buses', 'summary': 'Dey keep summer commute cool for just QR 2 per metro trip.'},
            'B': {'label': 'Fix AC to 24°C Eco Mode & Market-run Late Evenings', 'summary': 'Dey balance comfort with controlled Kahramaa bills.'},
            'C': {'label': 'Collect Daily Uber/Karwa Everywhere & Leave AC at 18°C', 'summary': 'Dey push up monthly QAR burn noticeably.'},
        },
    },
    'qa_doh_05_doha_zero_income_tax_savings': {
        'title': '0% Personal Income Tax & USD-Pegged Riyal Stability Wahala & Move',
        'description': 'For ground: With 0% personal income tax and QAR pegged to the US Dollar (3.64 QAR = $1), disciplined budgeting in Doha lets you keep nearly every Riyal earned.',
        'choices': {
            'A': {'label': 'Fix auto Monthly Savings Into USD/QAR Reserve Account', 'summary': 'Dey build serious relocation wealth sharp-sharp.'},
            'B': {'label': 'Wire Disciplined Monthly Remittance Home to Nigeria', 'summary': 'Dey help family while preserving local runway.'},
            'C': {'label': 'Flex Surplus on Luxury Mall Dining Every single Weekend', 'summary': 'Na so e go be: easy to let lifestyle creep eat the tax-free advantage.'},
        },
    },
    'qa_doh_06_ooredoo_voip_calling_lagos': {
        'title': 'VoIP Calling Restrictions & Staying Connected With Lagos Wahala & Move',
        'description': 'Standard WhatsApp voice/video calls get block on Qatar networks, wey dey ask for approved calling plans or Ooredoo/Vodafone international minute bundles to speak clearly with family in Lagos.',
        'choices': {
            'A': {'label': 'Turn on Ooredoo/Vodafone Nigeria International Pack + Zoom', 'summary': 'Na so e go be: clear, reliable calls with family at predictable cost.'},
            'B': {'label': 'Go use Voice Notes & Scheduled Video Links Only', 'summary': 'Dey save QAR with slightly less spontaneous contact.'},
            'C': {'label': 'Go pay Standard Per-Minute International Roaming Rates', 'summary': 'Dey drain mobile credit well-well fast.'},
        },
    },
    'qa_doh_07_nigerian_community_al_mansoura': {
        'title': 'Doha Nigerian Community Gathering & Souq Grocery Leave',
        'description': 'For ground: Connecting with the vibrant Nigerian community around Al Mansoura and Najma for home-style cooking, job leads, and weekend football keeps morale strong.',
        'choices': {
            'A': {'label': 'Enter Community Potluck & Bulk-Go buy Ingredients at Lulu', 'summary': 'Dey boost happiness while keeping grocery spend smart.'},
            'B': {'label': 'Attend Free Networking Meetup Only (Sharp Move)', 'summary': 'Na so e go be: expands contacts at zero cost.'},
            'C': {'label': 'Chill Isolated in Room After Hustle Every single Day', 'summary': 'Na so e go be: raises loneliness and stress over time.'},
        },
    },
    'qa_doh_08_ramadan_working_hours_pace': {
        'title': 'Ramadan Reduced Hustle Hours & Cultural Etiquette',
        'description': "For ground: During Ramadan, private-sector workdays shorten legally to 6 hours, daytime public eating is restricted, and lively evening Iftar buffets transform Doha's rhythm.",
        'choices': {
            'A': {'label': 'Go use Shorter Days for Rest, Upskilling & Respectful Etiquette', 'summary': 'Na so e go be: recharges energy and deepens workplace goodwill.'},
            'B': {'label': 'Leave Affordable Home Iftar With Colleagues', 'summary': 'Dey build lasting local friendships cleanly.'},
            'C': {'label': 'Overspend on 5-Star Hotel Iftar Tents Weekly (Sharp Move)', 'summary': 'Na so e go be: fun hospitality but quietly strains QAR savings.'},
        },
    },
    'qa_doh_09_student_education_city_housing': {
        'title': 'Education City Campus Housing vs. Off-Campus Al Rayyan Flat Wahala & Move',
        'description': "Qatar Foundation's Education City dorms include utilities and tram access, whereas renting off-campus dey ask for paying separate deposits and metro commuting.",
        'choices': {
            'A': {'label': 'Chill in Education City Housing With Free Tram & Utilities', 'summary': 'Na so e go be: predictable all-in budget and zero commute stress.'},
            'B': {'label': 'Share Flat Near Green Line Metro in Al Rayyan (Sharp Move)', 'summary': 'Na so e go be: slightly lower rent with manageable metro commute.'},
            'C': {'label': 'Take Solo Furnished Studio in The Pearl', 'summary': 'Na so e go be: far above typical student budget.'},
        },
    },
    'qa_doh_10_student_on_campus_assistantship': {
        'title': 'University Research / Student Worker Stipend Opportunity Wahala & Move',
        'description': 'As off-campus work is restricted on Qatari student visas, landing an authorized on-campus lab or library assistantship provides legal QAR income and faculty mentorship.',
        'choices': {
            'A': {'label': 'Collect Authorized On-Campus Research Assistantship', 'summary': 'Dey add lawful QAR income while staying 100% visa compliant.'},
            'B': {'label': 'Collect Lighter Library Desk Hours During Exam Term', 'summary': 'Dey protect GPA with modest extra cash.'},
            'C': {'label': 'No do Campus Roles & Drain Savings Faster', 'summary': 'Na so e go be: more free time but thinner buffer.'},
        },
    },
    'qa_doh_11_job_hunter_visit_visa_extension': {
        'title': 'Waka go-to-Hustle Sponsorship Conversion & Visa Extension Fee',
        'description': 'Job hunting in Doha dey ask for securing a licensed Qatari employer sponsor before your entry/visit stay expires - extending stay or doing a visa run carries real QAR costs.',
        'choices': {
            'A': {'label': 'Renew Legally on Hayya/MOI Portal & Face Tier-1 Sponsors', 'summary': 'Na so e go be: maintains spotless immigration record while closing interviews.'},
            'B': {'label': 'Yarn well for Fast-Track Employment Offer With Channel QID Transfer', 'summary': 'Dey commot visa-extension burn sharp-sharp.'},
            'C': {'label': 'Pass date for Entry Visa Hoping an Offer Arrives Next Week', 'summary': 'Dey trigger QR 200/day overstay fines and deportation risk.'},
        },
    },
    'qa_doh_12_job_hunter_degree_attestation': {
        'title': 'Nigerian Degree & Police Clearance MOFA Attestation Hurdle Wahala & Move',
        'description': 'Before Qatari employers can issue a skilled professional QID, your Nigerian university degree gats get Ministry of Education, Foreign Affairs, Qatar Embassy, and Qatari MOFA attestation.',
        'choices': {
            'A': {'label': 'Finish Official MOFA Attestation Early via Courier', 'summary': 'Na so e go be: unblocks immediate skilled work-permit issuance.'},
            'B': {'label': 'Ask Employer PRO to Co-Sponsor Attestation Timeline (Sharp Move)', 'summary': 'Na so e go be: shares admin effort with minor start-date delay.'},
            'C': {'label': 'Bone Attestation Requirement Until Offer Signed', 'summary': 'Fit bring losing the job offer during onboarding.'},
        },
    },
    'qa_doh_13_worker_wps_probation_protection': {
        'title': 'Qatar Wage Protection System (WPS) & 6-Month Probation Cross-check',
        'description': "Under Qatar's Wage Protection System (WPS), salaries gats land electronically into a Qatari bank account on time - and passing probation unlocks full end-of-service gratuity accrual.",
        'choices': {
            'A': {'label': 'Cross-check well WPS Salary Transfers & Contract Registered on ADLSA', 'summary': 'Dey protect all statutory labour rights and gratuity.'},
            'B': {'label': 'Grow Cross-Team Visibility During 6-Month Probation', 'summary': 'Dey make strong long-term career trajectory in Doha.'},
            'C': {'label': 'Collect Informal Cash Salary Outside WPS', 'summary': 'Dey commot legal wage protection and complicates bank loans.'},
        },
    },
    'qa_doh_14_worker_annual_flight_allowance': {
        'title': 'Employer Housing/Transport Allowance & Annual Home Ticket Wahala & Move',
        'description': 'For ground: Your Doha employment package includes an annual return ticket allowance to Lagos (LOS) or housing-furnishing reimbursement - providing a welcome QAR windfall.',
        'choices': {
            'A': {'label': 'Collect cash Allowance Into QAR/USD Emergency Savings', 'summary': 'Dey max out financial security for Year 2.'},
            'B': {'label': 'Go book Channel Qatar Airways Trip Home to Waka go Family', 'summary': 'Na so e go be: huge emotional recharge with zero salary dent.'},
            'C': {'label': 'Flex Allowance on Impulse Electronics Step up', 'summary': 'Na so e go be: short-lived thrill with no reserve growth.'},
        },
    },
    'qa_doh_15_doha_family_remittance_rate': {
        'title': 'QAR-to-NGN Remittance Corridor & Family Support Wahala & Move',
        'description': 'For ground: Relatives in Nigeria celebrate your Doha move and request support for a family project - comparing licensed exchange houses (Al Fardan / Alfardan / fintech) saves steep fees.',
        'choices': {
            'A': {'label': 'Wire a Capped, Planned Amount via Licensed Low-Fee Exchange', 'summary': 'Dey support loved ones while keeping your QAR runway intact.'},
            'B': {'label': 'Wire Larger Unplanned Transfer Sharp-sharp', 'summary': 'Na so e go be: eases family urgency while shrinking Doha buffer.'},
            'C': {'label': 'Yarn Clear Quarterly Support Plan', 'summary': 'Dey set healthy long-term financial boundaries.'},
        },
    },
    'za_jnb_01_vfs_dha_visa_backlog': {
        'title': 'Department of Home Affairs (DHA) & VFS Permit Renewal Backlog Wahala & Move',
        'description': 'VFS Global submission fees, police clearance renewals, and DHA adjudication queues in Gauteng dey ask for careful timing so your legal status never lapses.',
        'choices': {
            'A': {'label': 'Submit VFS Renewal 60+ Days Early With Finish Checklist', 'summary': 'Dey keep your VFS receipt valid under DHA directives cleanly.'},
            'B': {'label': 'Hire Registered Immigration Practitioner for Audit', 'summary': 'Dey reduce rejection risk at an upfront advisory fee.'},
            'C': {'label': 'Drop VFS Filing Until Final Fortnight', 'summary': 'Fit bring late-filing complications and severe stress.'},
        },
    },
    'za_jnb_02_eskom_backup_inverter_setup': {
        'title': 'Eskom Grid Outages & Mini-UPS / Inverter Backup Setup Wahala & Move',
        'description': 'Even when Eskom load-shedding eases, localized Johannesburg City Power outages fit cut off Wi-Fi and laptops mid-call unless you invest in a mini-UPS and portable power station.',
        'choices': {
            'A': {'label': 'Go buy Router Mini-UPS + Mid-Range Lithium Power Station', 'summary': 'Dey keep fibre and laptop online through outages cleanly.'},
            'B': {'label': 'Go use Estate Backup Power & Coffee-Market-run Wi-Fi on Outage Days', 'summary': 'Na so e go be: lower upfront ZAR spend with occasional commute friction.'},
            'C': {'label': 'No do Backup Power & No meet Client/Class Deadlines', 'summary': 'Dey trigger avoidable work and academic stress.'},
        },
    },
    'za_jnb_03_sars_tax_number_and_fnb': {
        'title': 'SARS Tax Reference Number & FICA Keep Account Verification',
        'description': 'Opening a full South African bank account (FNB / Standard Keep / Capitec) and avoiding penalty payroll tax dey ask for strict FICA proof-of-address and SARS eFiling registration.',
        'choices': {
            'A': {'label': 'Go register SARS eFiling & Drop Lease FICA Pack in Week 1', 'summary': 'Na so e go be: unblocks smooth ZAR salary EFTs and local debit orders.'},
            'B': {'label': 'Go use Basic Non-Resident Account As Waiting for Lease', 'summary': 'Na so e go be: works temporarily with lower transfer limits.'},
            'C': {'label': 'Postpone SARS Tax Number Past First Payroll', 'summary': 'Dey trigger temporary higher PAYE deductions.'},
        },
    },
    'za_jnb_04_gautrain_vs_ehailing_commute': {
        'title': 'Sandton / Midrand Commute: Gautrain Gold Card vs. Daily Uber Wahala & Move',
        'description': 'Johannesburg wide well and private safety matters - relying on daily Bolt/Uber rides between Midrand, Rosebank, and Sandton sharp-sharp exceeds a structured Gautrain pass.',
        'choices': {
            'A': {'label': 'Top up 44-Trip Gautrain Commuter Pass + Feeder Bus', 'summary': 'Na so e go be: safe, punctual commute at controlled monthly ZAR cost.'},
            'B': {'label': 'Share Carpool With Trusted Estate Colleagues', 'summary': 'Dey cut transport spend and builds workplace community.'},
            'C': {'label': 'Collect Solo Peak-Hour Uber Across Joburg Daily', 'summary': 'Low-key drains ZAR savings every month.'},
        },
    },
    'za_jnb_05_medical_aid_gap_cover': {
        'title': 'Mandatory South African Medical Aid & Private Clinic Co-Go pay',
        'description': 'South African study visas legally dey ask for registered South African medical aid (e.g., Momentum / Discovery), and private GP or dental visits fit still bring out-of-pocket co-pays.',
        'choices': {
            'A': {'label': 'Go use Network GP on Medical Aid Plan & Collect Pharmacy Rebate', 'summary': 'Dey keep private medical care affordable and compliant.'},
            'B': {'label': 'Go pay Private Walk-In Clinic Cash Rate Out of Network', 'summary': 'Na so e go be: fast care at higher immediate ZAR outlay.'},
            'C': {'label': 'Allow Medical Aid Lapse to Hold Monthly Cash', 'summary': 'Na so e go be: breaches visa conditions and exposes you to steep hospital bills.'},
        },
    },
    'za_jnb_06_highveld_winter_cold_snap': {
        'title': 'June–July Highveld Frosty Nights & Prepaid Heater Spike Wahala & Move',
        'description': "For ground: At 1,750m altitude, Johannesburg's dry June–July winter nights drop near 1°C inside uninsulated tiled flats - driving up prepaid electricity token purchases.",
        'choices': {
            'A': {'label': 'Go buy Electric Blanket, Thick Duvet & Fleece Layers', 'summary': 'Dey keep warm cheaply without burning prepaid electricity units.'},
            'B': {'label': 'Leave Oil-Fin Heater Only in Evening Hours', 'summary': 'Na so e go be: comfortable with moderate prepaid electricity rise.'},
            'C': {'label': 'Leave Fan Heaters Overnight Every single Day', 'summary': 'Na so e go be: triples prepaid power token spend.'},
        },
    },
    'za_jnb_07_nigerian_community_randburg_sandton': {
        'title': 'Nigerian Professional Network & Randburg African Market Wahala & Move',
        'description': 'For ground: Connecting with Nigerian professionals in Sandton/Rosebank and picking up fresh yam, suya spices, and plantain in Randburg builds a trusted safety and mentorship circle.',
        'choices': {
            'A': {'label': 'Enter Verified Nigerian Professionals Forum & Pack Home Meals', 'summary': 'Na so e go be: great emotional anchor and career referrals.'},
            'B': {'label': 'Market-run Essentials & Hold Quiet Weekend Routine', 'summary': 'Na so e go be: budget-friendly with steady calm.'},
            'C': {'label': 'Flex Heavily at Upscale Sandton Lounges Every single Weekend', 'summary': 'Dey drain ZAR reserve sharp-sharp.'},
        },
    },
    'za_jnb_08_family_remittance_zar_ngn': {
        'title': 'Urgent Family Transfer Back to Lagos (ZAR → NGN) Wahala & Move',
        'description': 'For ground: Family back home requests urgent help with school fees or medical bills - comparing licensed South African ADLA remittance providers saves steep bank wire charges.',
        'choices': {
            'A': {'label': 'Wire Budgeted Amount via Licensed Low-Fee Remittance App', 'summary': 'Dey protect local rent while helping family reliably.'},
            'B': {'label': 'Wire Full Requested Sum Sharp-sharp', 'summary': 'Dey choke your Joburg monthly reserve.'},
            'C': {'label': 'Hold on Until Next Quarter With Honest Budget Update', 'summary': 'Na so e go be: preserves runway with brief family friction.'},
        },
    },
    'za_jnb_09_student_wits_uj_20hr_cap': {
        'title': 'South African Study Visa 20-Hour/Week Limit & Campus Tutoring',
        'description': 'For ground: Higher-education study visa holders in South Africa are legally permitted up to 20 hours/week of part-time work - making Wits/UJ tutoring or lab assistantships ideal compliant income.',
        'choices': {
            'A': {'label': 'Go apply for Wits/UJ Department Tutoring Within 20h/wk Limit', 'summary': 'Dey add lawful ZAR income and builds academic references.'},
            'B': {'label': 'Collect Weekend Retail Shifts Within Legal Hours', 'summary': 'Na so e go be: steady cash with slightly more fatigue.'},
            'C': {'label': 'Hustle Off-Go book Shifts Exceeding Study Visa Hours', 'summary': 'Fit bring DHA visa cancellation.'},
        },
    },
    'za_jnb_10_student_international_levy_saqa': {
        'title': 'International Student Registration Levy & SAQA Evaluation Wahala & Move',
        'description': 'South African universities dey ask for SAQA foreign-qualification verification and upfront international student registration deposits before releasing full semester timetables.',
        'choices': {
            'A': {'label': 'Drop SAQA Dossier & Fix up University Instalment Plan', 'summary': 'Dey clear registration smoothly without emptying bank balance.'},
            'B': {'label': 'Go pay Full Levy Upfront to Unlock Early Bird Discount', 'summary': 'Na so e go be: immediate cash hit with clean semester standing.'},
            'C': {'label': 'Postpone SAQA Submission Past Registration Cutoff', 'summary': 'Dey trigger late registration penalty and course hold.'},
        },
    },
    'za_jnb_11_job_hunter_critical_skills_list': {
        'title': 'DHA Critical Skills Professional Body Registration Hurdle Wahala & Move',
        'description': 'For ground: South African employers heavily prioritize applicants who match the DHA Critical Skills List and hold professional-body confirmation (e.g., ECSA, SAICA, IITPSA).',
        'choices': {
            'A': {'label': 'Finish Professional Body Registration for Critical Skills', 'summary': 'Dey open Sandton corporate interviews and direct visa eligibility.'},
            'B': {'label': 'Collect Short Remote Consulting Contracts As Applying', 'summary': 'Dey protect ZAR cashflow during credential review.'},
            'C': {'label': 'Go apply Blindly to Roles Requiring Local Citizen Preference', 'summary': 'Dey chop runway with few callbacks.'},
        },
    },
    'za_jnb_12_job_hunter_contract_invoice_delay': {
        'title': 'Interim Consulting Invoice Delayed 30 Days by Client Wahala & Move',
        'description': "As bridging income in Johannesburg on short project gigs, a corporate client's accounts-payable cycle slips by 30 days right as estate rent is due.",
        'choices': {
            'A': {'label': 'Dip hand inside Emergency Buffer & Fix 50% Upfront Deposit Policy', 'summary': 'Dey protect rent on time and prevents future payment traps.'},
            'B': {'label': 'Pick Short Weekend Freelance Sprint to Bridge Gap', 'summary': 'Na so e go be: covers cash shortfall with extra fatigue.'},
            'C': {'label': 'Collect High-Interest Short-Term Loan App', 'summary': 'Dey trigger compounding debt stress.'},
        },
    },
    'za_jnb_13_worker_provident_fund_and_probation': {
        'title': 'Sandton Corporate Probation, Medical Aid Subsidy & UIF Cross-check',
        'description': 'For ground: Passing your 3-month Johannesburg corporate probation unlocks employer medical-aid contribution and confirms statutory UIF/provident-fund compliance on your IRP5 payroll.',
        'choices': {
            'A': {'label': 'Sign up in Employer Group Medical & Channel Savings to Reserve', 'summary': 'Dey boost net disposable ZAR cleanly every month.'},
            'B': {'label': 'Step up Medical Aid Tier for Full Hospital + Dental Cover', 'summary': 'Na so e go be: strong health security with balanced cashflow.'},
            'C': {'label': 'No do HR Benefits Onboarding Window', 'summary': 'Na so e go be: misses valuable employer contribution perks.'},
        },
    },
    'za_jnb_14_worker_13th_cheque_bonus': {
        'title': 'Annual Performance Bonus / 13th Cheque & SARS Tax Planning Wahala & Move',
        'description': 'For ground: Strong delivery during your first Johannesburg year earns a corporate performance bonus - giving you a major ZAR cushion heading into Year 2.',
        'choices': {
            'A': {'label': 'Hold Bonus in High-Yield ZAR/USD Reserve Account', 'summary': 'Na so e go be: locks in strong Year-2 financial security.'},
            'B': {'label': 'Sponsor Channel Flight Home to Lagos & Hold Rest in Savings', 'summary': 'Na so e go be: celebrates survival with family responsibly.'},
            'C': {'label': 'Enter loan for Luxury Car Deposit Sharp-sharp', 'summary': 'Dey turn a windfall into heavy monthly instalments.'},
        },
    },
    'za_jnb_15_sars_efiling_tax_refund': {
        'title': 'SARS eFiling Medical Aid Tax Credit Refund Wahala & Move',
        'description': 'For ground: Filing your SARS eFiling return with verified South African medical aid certificates unlocks the statutory Medical Scheme Fees Tax Credit refund.',
        'choices': {
            'A': {'label': 'Cross-check well IRP5 & Medical Certificate on SARS eFiling', 'summary': 'Na so e go be: credits lawful ZAR refund straight to your bank.'},
            'B': {'label': 'Go use Refund to Prepay Fibre & Backup Power Maintenance', 'summary': 'Na so e go be: lowers upcoming monthly bills.'},
            'C': {'label': 'No meet SARS Filing Season Deadline', 'summary': 'Fit bring administrative non-compliance penalties.'},
        },
    },
    'ke_nbo_01_ecitizen_alien_card_kra': {
        'title': 'eCitizen Foreign National Certificate (Alien Card) & KRA PIN Wahala & Move',
        'description': 'Foreigners staying in Kenya beyond 90 days gats register at Nyayo House via eCitizen for the Foreign National Certificate (Alien Card) and secure a KRA PIN for banking and M-Pesa upgrades.',
        'choices': {
            'A': {'label': 'Finish eCitizen Alien Card Biometrics & KRA PIN Early', 'summary': 'Dey open full Safaricom M-Pesa limits and local banking.'},
            'B': {'label': 'Go use Passport-Linked Account As Queuing for Alien Card', 'summary': 'Na so e go be: works for basics with lower transaction ceilings.'},
            'C': {'label': 'Bone 90-Day Foreigner Registration Rule', 'summary': 'Dey trigger Immigration late-registration penalties.'},
        },
    },
    'ke_nbo_02_sha_health_registration': {
        'title': 'Social Health Authority (SHA) Registration & Clinic Waka go',
        'description': 'For ground: Kenya transitioned from NHIF to the Social Health Authority (SHA) - registering early ensures coverage at accredited Nairobi hospitals when seasonal flu or altitude fatigue strikes.',
        'choices': {
            'A': {'label': 'Go register on SHA Portal & Go use Accredited Nairobi Clinic', 'summary': 'Dey keep healthcare compliant and affordable.'},
            'B': {'label': 'Go pay Cash at Private Westlands / Kilimani Clinic', 'summary': 'Na so e go be: fast care at higher immediate KES outlay.'},
            'C': {'label': 'No do Registration & Postpone Treatment', 'summary': 'Na so e go be: worsens health and stress unnecessarily.'},
        },
    },
    'ke_nbo_03_kilimani_rent_vs_ruaka_commute': {
        'title': 'Kilimani / Westlands Expat Take vs. Ruaka / Kasarani Commute',
        'description': 'For ground: Landlords in Kilimani and Westlands quote premium rents and service charges, whereas moving slightly out along Waiyaki Way or Ruaka cuts housing costs at the price of Nairobi traffic.',
        'choices': {
            'A': {'label': 'Yarn well for Service-Charge-Included Lease in Kileleshwa/Ruaka', 'summary': 'Dey protect monthly KES burn with manageable commute.'},
            'B': {'label': 'Chill Close to Westlands/Kilimani Hub & Walk to Hustle', 'summary': 'Dey save hours of traffic fatigue every week.'},
            'C': {'label': 'Sign Overpriced Furnished Serviced Apartment Month-to-Month (Sharp Move)', 'summary': 'Dey chop through KES savings rapidly.'},
        },
    },
    'ke_nbo_04_nairobi_rainy_season_traffic': {
        'title': 'April–May Long Rains, Surge-Priced Bolt & Expressway Tolls Wahala & Move',
        'description': 'For ground: Heavy Nairobi rains flood junctions along Mombasa Road and Ngong Road - doubling Uber/Bolt surge pricing and making Nairobi Expressway tolls tempting to avoid 2-hour gridlock.',
        'choices': {
            'A': {'label': 'Shift Commute Off-Peak & Go use Reliable Matatu/SuperMetro', 'summary': 'Dey cut rainy-season transit spend well-well.'},
            'B': {'label': 'Share Bolt/Expressway Carpool With Colleagues', 'summary': 'Na so e go be: fast dry commute at shared KES cost.'},
            'C': {'label': 'Go book Solo Surge-Priced Uber Twice Daily All Month', 'summary': 'Dey push up monthly transport burn sharply.'},
        },
    },
    'ke_nbo_05_kplc_tokens_and_borehole_water': {
        'title': 'KPLC Prepaid Token Adjustment & Estate Water Tanker Fee Wahala & Move',
        'description': 'For ground: A dry spell brings extra estate water-bowser charges alongside higher KPLC fuel-cost electricity tariffs - catching unprepared tenants off guard.',
        'choices': {
            'A': {'label': 'Fix Energy-Saving Bulbs & Switch Cooking to LPG Gas', 'summary': 'Dey cut KPLC electricity token burn noticeably.'},
            'B': {'label': 'Go pay Estate Water & KPLC Buffer via M-Pesa Paybill', 'summary': 'Dey keep home running smoothly with predictable cash outflow.'},
            'C': {'label': 'Leave Electric Water Heater Continuously', 'summary': 'Na so e go be: doubles monthly KPLC token costs.'},
        },
    },
    'ke_nbo_06_mpesa_ecosystem_and_scam_shield': {
        'title': 'Mastering M-Pesa Ecosystem & Avoiding Fake Rental Agents Wahala & Move',
        'description': "For ground: Nairobi runs on M-Pesa - from groceries to rent - and new arrivals must stay sharp against 'viewing fee' fake house agents and social-engineering SMS scams.",
        'choices': {
            'A': {'label': 'Cross-check well Caretaker & Property Office Physically Before M-Pesa', 'summary': 'Dey protect your KES capital with zero fraud losses.'},
            'B': {'label': 'Go use Verified Real-Estate Portals With Receipted Viewing', 'summary': 'Na so e go be: small legitimate fee for safe apartment vetting.'},
            'C': {'label': 'Wire Deposit via M-Pesa Before Inspecting Apartment', 'summary': 'High risk of losing deposit cash sharp-sharp.'},
        },
    },
    'ke_nbo_07_nigerian_community_kilimani_nyama': {
        'title': 'Nigerian Diaspora Hangout & City Market Grocery Leave',
        'description': "For ground: Linking up with Nairobi's thriving Nigerian tech and creative community over suya, nyama choma, and City Market fresh produce makes East Africa feel like home.",
        'choices': {
            'A': {'label': 'Market-run Fresh Produce at Toi/City Market & Leave Friends', 'summary': 'Na so e go be: big morale boost at very affordable KES cost.'},
            'B': {'label': 'Enter Free Tech/Fintech Networking Mixer in Westlands', 'summary': 'Na so e go be: expands career network at near-zero spend.'},
            'C': {'label': 'Chop for High-End Westlands Restaurants Every single Night', 'summary': 'Low-key drains KES buffer.'},
        },
    },
    'ke_nbo_08_lagos_family_remittance_kes': {
        'title': 'Cross-Border Africa Remittance to Lagos Wahala & Move',
        'description': 'For ground: Relatives in Lagos reach out for support - using fast pan-African fintech corridors (M-Pesa Global / licensed transfer apps) avoids heavy correspondent bank fees.',
        'choices': {
            'A': {'label': 'Wire Planned Sum via Low-Fee M-Pesa Global / Fintech', 'summary': 'Na so e go be: fast Naira delivery without breaking Nairobi rent.'},
            'B': {'label': 'Wire Full Requested Amount Sharp-sharp', 'summary': 'Dey choke your monthly KES cushion.'},
            'C': {'label': 'Plan Bi-Monthly Support Limit Transparently', 'summary': 'Dey keep finances sustainable long-term.'},
        },
    },
    'ke_nbo_09_student_pass_ecitizen_renewal': {
        'title': 'Kenya Student Pass Renewal & University Semester Clearance Wahala & Move',
        'description': 'International students in Nairobi gats keep a valid eCitizen Student Pass (USD-pegged fee in KES) alongside semester tuition clearance at USIU, Strathmore, or UoN.',
        'choices': {
            'A': {'label': 'Renew Student Pass Early on eCitizen With Registrar Letter (Sharp Move)', 'summary': 'Dey keep immigration status spotless and avoids fines.'},
            'B': {'label': 'Fix up University Fee Instalment Plan', 'summary': 'Dey balance semester cashflow across months.'},
            'C': {'label': 'No meet Student Pass Renewal Cutoff', 'summary': 'Dey trigger late-renewal penalties and exam clearance hold.'},
        },
    },
    'ke_nbo_10_student_campus_innovation_grant': {
        'title': 'Nairobi University Innovation Lab / Research Stipend Wahala & Move',
        'description': 'For ground: Joining a university innovation hub or paid research project in Nairobi earns a modest KES stipend while connecting you directly with Silicon Savannah founders.',
        'choices': {
            'A': {'label': 'Enter Paid Research Sprint & Keep Stipend Into M-Shwari', 'summary': 'Dey make strong student buffer and academic CV.'},
            'B': {'label': 'Go use Lab Network to Land Post-Graduation Mentors', 'summary': 'Na so e go be: high career leverage with manageable workload.'},
            'C': {'label': 'No do Campus Labs to Follow Unverified Side Gigs', 'summary': 'Na so e go be: misses structured mentorship.'},
        },
    },
    'ke_nbo_11_job_hunter_class_d_permit_wall': {
        'title': 'Class D Hustle Permit Sponsorship Sort & iHub Networking',
        'description': 'For ground: Local Kenyan SMEs rarely sponsor foreign Class D work permits because of statutory fees and local-understudy rules - making regional NGOs, UN agencies, and pan-African fintechs your best targets.',
        'choices': {
            'A': {'label': 'Face UN/NGOs, Regional Banks & Silicon Savannah Fintechs', 'summary': 'Na so e go be: targets employers experienced with Class D permits.'},
            'B': {'label': 'Present Short Paid Advisory Pilot to Demonstrate Impact', 'summary': 'Na so e go be: converts hesitant founders into committed sponsors.'},
            'C': {'label': 'Go apply Only to Local Entry-Level Listings', 'summary': 'Dey stretch job hunt while KES savings decline.'},
        },
    },
    'ke_nbo_12_job_hunter_coworking_and_pitch_burn': {
        'title': 'Westlands / Kilimani Coworking & Client Coffee Burn Wahala & Move',
        'description': 'For ground: Networking across Nairobi Garage, Ikigai, and Westlands cafes brings strong startup leads - but daily coffee meetings and Uber hops silently add up.',
        'choices': {
            'A': {'label': 'Go use Home Fibre & Attend Free Tech Demo Days Only', 'summary': 'Dey build Nairobi network without draining KES.'},
            'B': {'label': 'Go buy 5-Day Flex Coworking Pass for Key Interviews', 'summary': 'Na so e go be: sharp professional presence at controlled spend.'},
            'C': {'label': 'Go pay Full Private Desk + Daily Café Lunches', 'summary': 'Accelerates runway burn sharp-sharp.'},
        },
    },
    'ke_nbo_13_worker_kra_paye_nssf_audit': {
        'title': 'Nairobi Probation & Statutory Deductions (PAYE, NSSF, Housing Levy) Wahala & Move',
        'description': 'For ground: Reviewing your first Kenyan payslip confirms PAYE, NSSF, SHA, and the statutory Affordable Housing Levy are remitted cleanly on iTax during your 3–6 month probation.',
        'choices': {
            'A': {'label': 'Cross-check well KRA iTax Ledger & Drop 90-Day Probation Milestones', 'summary': 'Na so e go be: locks in permanent role and spotless tax record.'},
            'B': {'label': 'Cross-check Payslip Quarterly & Grow Local Mentors', 'summary': 'Na so e go be: balanced effort with steady progress.'},
            'C': {'label': 'Bone Statutory Remittances Until Permit Renewal', 'summary': 'Fit bring surprise KRA compliance blocks later.'},
        },
    },
    'ke_nbo_14_worker_east_africa_per_diem': {
        'title': 'East Africa Regional Hustle Trip & Per Diem Allowance',
        'description': 'For ground: Your Nairobi employer sends you on a regional client rollout to Kampala or Dar es Salaam - bringing paid travel per diems and strong leadership visibility.',
        'choices': {
            'A': {'label': 'Hold Unused Per Diem in KES/USD Reserve', 'summary': 'Na so e go be: directly strengthens Year-1 financial cushion.'},
            'B': {'label': 'Go use Trip to Grow Pan-African Industry Alliances', 'summary': 'Na so e go be: high career upside with solid cash gain.'},
            'C': {'label': 'Pile Back-to-Back Trips If you no get Rest Days', 'summary': 'Na so e go be: extra cash at elevated fatigue cost.'},
        },
    },
    'ke_nbo_15_sacco_or_mmf_yield_boost': {
        'title': 'Regulated Kenyan Money Market Sponsor (MMF) Yield Credit',
        'description': 'Parking your emergency KES buffer in a CMA-regulated Kenyan Money Market Sponsor earns competitive interest - helping offset inflation smoothly.',
        'choices': {
            'A': {'label': 'Grow MMF Interest Into Emergency Runway', 'summary': 'Na so e go be: smart, liquid protection for Year 1.'},
            'B': {'label': 'Pull Interest to Cover Monthly KPLC & Fibre Bills', 'summary': 'Na so e go be: directly eases recurring monthly burn.'},
            'C': {'label': 'Follow Unregulated High-Return Schemes', 'summary': 'Na so e go be: severe risk of losing principal savings.'},
        },
    },
    'sg_sin_01_mom_pass_and_singpass': {
        'title': 'MOM Pass Card Issuance, Biometrics & Singpass Activation Wahala & Move',
        'description': 'For ground: Completing Ministry of Manpower (MOM) or ICA biometrics and activating Singpass unlocks DBS/OCBC digital banking, PayNow QR transfers, and IRAS tax portals across Singapore.',
        'choices': {
            'A': {'label': 'Go book MOM/ICA Biometrics in Week 1 & Turn on Singpass', 'summary': 'Dey open seamless PayNow QR and DBS/OCBC banking fast.'},
            'B': {'label': 'Go use Multi-Currency Travel Card Until Singpass Dey clear', 'summary': 'Na so e go be: smooth bridge with minor FX spread.'},
            'C': {'label': 'Postpone Pass Registration Beyond IPA Validity Window', 'summary': 'Fit bring invalidating your In-Principle Approval letter.'},
        },
    },
    'sg_sin_02_hdb_stamp_duty_and_aircon': {
        'title': 'IRAS Tenancy Stamp Duty & Mandatory Quarterly Aircon Servicing Wahala & Move',
        'description': 'Singapore residential leases legally dey ask for IRAS Stamp Duty within 14 days of signing - and almost every HDB/condo contract mandates quarterly professional aircon servicing with receipts.',
        'choices': {
            'A': {'label': 'Go pay IRAS Stamp Duty Online & Share Quarterly Aircon Service', 'summary': 'Dey protect your full refundable deposit cleanly.'},
            'B': {'label': 'Go book Standard Servicing Only Before Lease Inspection', 'summary': 'Dey save a bit now but risks landlord pushback.'},
            'C': {'label': 'Bone Stamp Duty & Aircon Clause in Tenancy Agreement', 'summary': 'Dey trigger IRAS late penalties and deposit deductions.'},
        },
    },
    'sg_sin_03_hawker_centre_vs_cafe_budget': {
        'title': 'Hawker Centre S$5 Meals vs. CBD Café & Restaurant Creep Wahala & Move',
        'description': "For ground: Singapore's UNESCO-listed hawker centres offer hot meals for S$4.50–S$6, whereas dining at Raffles Place/Orchard cafes with 10% service charge + 9% GST easily hits S$28+ per meal.",
        'choices': {
            'A': {'label': 'Chop Smart at Neighbourhood Hawker Centres & Pack Weekends', 'summary': 'Dey keep monthly food costs low with zero sacrifice in quality.'},
            'B': {'label': 'Pair Hawker Weekdays With Occasional Social Dinners', 'summary': 'Na so e go be: balanced social life and steady SGD spend.'},
            'C': {'label': 'Chop for CBD Cafes & Request GrabFood Daily', 'summary': 'Na so e go be: rapidly inflates monthly SGD burn.'},
        },
    },
    'sg_sin_04_mrt_simplygo_and_tropical_rain': {
        'title': 'Monsoon Downpours, Pick Surge & MRT Distance-Based Fares',
        'description': 'Sudden equatorial thunderstorms trigger 2x Pick car surges across Singapore - while covered MRT walkways and SimplyGo transit keep commutes dry and cheap.',
        'choices': {
            'A': {'label': 'Hold Compact Umbrella & Stick to Covered MRT/Bus Network', 'summary': 'Dey save hundreds of SGD during monsoon months.'},
            'B': {'label': 'Go use Pick Only for Late-Night Trips After MRT Closes', 'summary': 'Na so e go be: smart balance of safety and budget.'},
            'C': {'label': 'Go book Surge-Priced Pick Cars Every single Rainy Morning', 'summary': 'Low-key eats into monthly savings.'},
        },
    },
    'sg_sin_05_private_clinic_vs_polyclinic': {
        'title': 'Uninsured GP Clinic Waka go & Dental Checkup in Singapore',
        'description': 'Foreign residents no dey get Singapore citizen healthcare subsidies - so an unexpected fever, dental filling, or specialist referral dey ask for clear insurance awareness.',
        'choices': {
            'A': {'label': 'Go use Employer/University Panel GP Clinic & Cross-check well Cover', 'summary': 'Dey keep co-pays tiny and paperwork smooth.'},
            'B': {'label': 'Waka go Neighbourhood GP Clinic for Prompt Treatment', 'summary': 'Na so e go be: reasonable flat fee for quick recovery.'},
            'C': {'label': 'Rush go Private Hospital A&E for Non-Emergency', 'summary': 'Dey trigger steep S$150+ surcharge bills.'},
        },
    },
    'sg_sin_06_hdb_landlord_house_rules': {
        'title': "Live-In HDB Landlord 'Light Cooking Only' Rule & Room Switch Wahala & Move",
        'description': 'Plenty live-in HDB room landlords restrict heavy frying or jollof/stew cooking - pushing Nigerian new Japa arrivals to either adapt with hawker meals or move to a co-living flat with full kitchen access.',
        'choices': {
            'A': {'label': 'Share Full-Cooking Co-Living Flat With Expat Flatmates (Sharp Move)', 'summary': 'Na so e go be: restores full kitchen freedom and comfort.'},
            'B': {'label': 'Obey Light-Cooking Rule & Chop Affordable Hawker Food', 'summary': 'Dey keep lower HDB rent intact smoothly.'},
            'C': {'label': 'Drag matter with Live-In Landlord & Break Lease Early', 'summary': 'Fit bring forfeiting security deposit.'},
        },
    },
    'sg_sin_07_african_diaspora_singapore': {
        'title': 'Nigerian & African Professionals Meetup in Marina Bay Wahala & Move',
        'description': "For ground: Meeting fellow Nigerians working across Singapore's fintech, shipping, and university sectors over weekend supper brings rare belonging 10,000 km from Lagos.",
        'choices': {
            'A': {'label': 'Enter Community Dinner & Swap Practical Singapore Tips', 'summary': 'Dey lift morale and unlocks helpful local advice.'},
            'B': {'label': 'Link up via Coffee Chat & WhatsApp Group', 'summary': 'Na so e go be: budget-friendly social support.'},
            'C': {'label': 'Hustle 7 Days a Week With Zero Social Outlets', 'summary': 'Na so e go be: accelerates quiet burnout.'},
        },
    },
    'sg_sin_08_family_remittance_sgd_ngn': {
        'title': 'High-Value SGD → NGN Family Support Transfer Wahala & Move',
        'description': 'For ground: With the strong Singapore Dollar, family back home requests help for an urgent bill - comparing MAS-licensed digital remittance apps saves steep wire spreads.',
        'choices': {
            'A': {'label': 'Wire Fixed Budgeted Transfer via MAS-Licensed Fintech', 'summary': 'Na so e go be: best exchange rate while protecting Singapore rent.'},
            'B': {'label': 'Wire Larger Unplanned Transfer Sharp-sharp', 'summary': 'Na so e go be: relieves home urgency at higher runway pressure.'},
            'C': {'label': 'Settle Quarterly Family Support Plan Clearly', 'summary': 'Dey keep cashflow predictable all year.'},
        },
    },
    'sg_sin_09_student_16hr_mom_cap': {
        'title': 'Student Pass 16-Hour/Week Term Limit & NUS/NTU Campus Role',
        'description': 'Under MOM rules, full-time Student Pass holders at approved Singapore universities fit work up to 16 hours/week during term - private-school students face stricter work bans.',
        'choices': {
            'A': {'label': 'Collect Authorized University TA / Lab Hours (<= 16h/wk)', 'summary': 'Dey add lawful SGD income while safeguarding Student Pass.'},
            'B': {'label': 'Face Full-Time Vacation Internship During Term Break', 'summary': 'Na so e go be: higher break earnings with zero term-time overload.'},
            'C': {'label': 'Collect Unauthorized Off-Campus Shifts If you no get Approval', 'summary': 'Fit bring immediate ICA Student Pass revocation.'},
        },
    },
    'sg_sin_10_student_hall_vs_hdb_rent': {
        'title': 'University Hostel Allocation vs. Private HDB Room Take',
        'description': 'For ground: Securing a subsidized campus hostel room at NUS/NTU/SMU costs a fraction of private Singapore HDB/condo rents, but rooms are competitive.',
        'choices': {
            'A': {'label': 'Go apply Early for Campus Hostel & Enter Student Council Points', 'summary': 'Dey keep student housing well-well below market rates.'},
            'B': {'label': 'Share HDB Common Room Along Green/East-West MRT Line (Sharp Move)', 'summary': 'Na so e go be: manageable rent with fast MRT commute.'},
            'C': {'label': 'Take Private Condo Studio Near Orchard', 'summary': 'Na so e go be: rapidly exhausts student SGD funds.'},
        },
    },
    'sg_sin_11_job_hunter_compass_ep_threshold': {
        'title': 'MOM COMPASS Framework & Employment Pass Salary Floor Wahala & Move',
        'description': "To hire a foreign professional on an Employment Pass (EP), Singapore employers gats pass MOM's 40-point COMPASS assessment and meet strict qualifying salary floors (S$5,000+ / S$5,500+ in finance).",
        'choices': {
            'A': {'label': 'Pre-Cross-check well Degree via MOM-Approved Background Agency & Face Shortage Roles', 'summary': 'Dey boost COMPASS score and speeds up EP approval.'},
            'B': {'label': 'Face Regional MNCs With Strong Diversity/COMPASS Scores', 'summary': 'Dey focus applications where sponsorship is realistic.'},
            'C': {'label': 'Go apply to Small Local Shops Below S-Pass/EP Quotas', 'summary': 'Dey chop high Singapore rent with zero sponsorship path.'},
        },
    },
    'sg_sin_12_job_hunter_short_stay_burn': {
        'title': 'High Short-Term Co-Living Burn During Final Interview Loops Wahala & Move',
        'description': 'For ground: Singapore law enforces a 3-month minimum residential lease on private properties (6 months on HDB) - making short-term hotel/serviced-residence stays expensive while waiting for EP approval.',
        'choices': {
            'A': {'label': 'Go book Licensed Co-Living Room (3-Month Minimum) in Heartland MRT Zone', 'summary': 'Na so e go be: compliant and far cheaper than downtown hotels.'},
            'B': {'label': 'Yarn well for Remote Final Rounds Before Extending Chill', 'summary': 'Na so e go be: preserves SGD runway cleanly.'},
            'C': {'label': 'Renew Central Business District Hotel Night-by-Night', 'summary': 'Na so e go be: severe cash drain on job-hunter savings.'},
        },
    },
    'sg_sin_13_worker_low_iras_tax_advantage': {
        'title': 'Singapore Low Progressive Tax & No Monthly PAYE Withholding Wahala & Move',
        'description': 'Singapore no dey commot monthly income tax from EP salaries (IRAS bills annually in Year 2) and rates are among the lowest globally - meaning you MUST set aside a small tax reserve while enjoying high net cashflow.',
        'choices': {
            'A': {'label': 'Fix auto 8% Monthly IRAS Tax Reserve + High-Yield DBS Savings', 'summary': 'Na so e go be: zero Year-2 tax shock while growing net worth fast.'},
            'B': {'label': 'Fix Up IRAS 12-Month Interest-Free GIRO Plan Early', 'summary': 'Dey balance future tax payments painlessly.'},
            'C': {'label': 'Flex 100% of Gross Salary Assuming Zero Tax Exists', 'summary': 'Dey set up a painful lump-sum IRAS bill next April.'},
        },
    },
    'sg_sin_14_worker_aws_13th_month_bonus': {
        'title': 'Singapore Annual Wage Supplement (AWS / 13th-Month Bonus) Wahala & Move',
        'description': 'Plenty Singapore employers pay a customary Annual Wage Supplement (AWS) or year-end performance bonus - giving your Year-1 SGD buffer a major lift.',
        'choices': {
            'A': {'label': 'Keep AWS in Liquid SGD Reserve & Pre-Sponsor IRAS Tax', 'summary': 'Na so e go be: bulletproofs your Year-2 relocation finances.'},
            'B': {'label': 'Wire Celebration Support to Family & Keep Majority', 'summary': 'Na so e go be: shares joy while staying financially strong.'},
            'C': {'label': 'Blow Entire Bonus on Luxury Watch & Orchard Shopping', 'summary': 'Na so e go be: zero lasting financial cushion.'},
        },
    },
    'sg_sin_15_cpf_exempt_and_skills_upskill': {
        'title': 'Regional FinTech Conference & Career Networking Dividend Wahala & Move',
        'description': "For ground: Participating in Singapore's vibrant tech/finance ecosystem (e.g., FinTech Festival / community workshops) brings a paid freelance/speaking honorarium or referral bonus.",
        'choices': {
            'A': {'label': 'Keep Honorarium & Follow Up With 5 Key Contacts', 'summary': 'Na so e go be: grows both SGD cashflow and long-term network.'},
            'B': {'label': 'Put back Half Into Certification Exam Fee', 'summary': 'Na so e go be: sharpens profile for higher-band EP roles.'},
            'C': {'label': 'No do Ecosystem Events Completely', 'summary': 'Na so e go be: quiet routine with missed opportunities.'},
        },
    },
    'nz_akl_01_ird_number_non_notified_45pct': {
        'title': 'Inland Revenue (IRD) Number & 45% Non-Notified Tax Rate Risk Wahala & Move',
        'description': 'Before you supply your New Zealand IRD number and tax code (e.g. M) to your employer, Inland Revenue mandates a steep 45% non-notified PAYE withholding rate on your wages.',
        'choices': {
            'A': {'label': 'Go apply Online for IRD Number & Open ANZ/ASB Account in Week 1', 'summary': 'Na so e go be: locks in normal progressive PAYE from your very first paycheck.'},
            'B': {'label': 'Fix IRD After First Go pay & Collect Annual IRD Refund Later', 'summary': 'Na so e go be: temporary cash squeeze until tax year reconciliation.'},
            'C': {'label': 'Bone Employer IR330 Tax Code Form', 'summary': 'Dey keep 45% non-notified withholding running.'},
        },
    },
    'nz_akl_02_weekly_rent_and_tenancy_bond': {
        'title': 'Auckland Weekly Take Cycle & Tenancy Services Bond Lodgement',
        'description': "New Zealand rents dey bill weekly (not monthly) and landlords must lodge up to 4 weeks' bond with Tenancy Services (MBIE) within 23 working days.",
        'choices': {
            'A': {'label': 'Verify Official MBIE Bond Receipt & Fix auto Weekly Take AP', 'summary': 'Dey protect refundable bond and avoids missed weekly payments.'},
            'B': {'label': 'Enter Established Flatshare on Trade Me If you no get Main Lease Risk', 'summary': 'Na so e go be: lower upfront bond and shared power/fibre bills.'},
            'C': {'label': 'Go pay Bond in Cash If you no get Signed Tenancy Agreement', 'summary': 'Fit bring losing legal Tenancy Tribunal protection.'},
        },
    },
    'nz_akl_03_auckland_groceries_paknsave': {
        'title': "Island Grocery Prices: Pak'nSave Bulk vs. Convenience Shopping Wahala & Move",
        'description': "As New Zealand is an island nation, imported groceries and fresh produce in winter cost well-well - shopping smart at Pak'nSave and Avondale Sunday Market saves hundreds.",
        'choices': {
            'A': {'label': "Market-run Avondale Sunday Market + Pak'nSave Weekly Bulk Leave", 'summary': 'Trims monthly grocery burn well-well.'},
            'B': {'label': 'Pack Seasonal Produce & Share Bulk Rice With Flatmates', 'summary': 'Na so e go be: steady savings and home-cooked nutrition.'},
            'C': {'label': 'Market-run Daily at CBD Convenience Stores & Request Uber Eats', 'summary': 'Na so e go be: rapidly inflates monthly NZD food spend.'},
        },
    },
    'nz_akl_04_at_hop_weekly_cap_and_rain': {
        'title': 'Auckland AT HOP NZ$50 Weekly Fare Limit & Rainy Commutes',
        'description': "For ground: Auckland Transport's AT HOP card caps weekly bus/train/inner-ferry fares at NZ$50 - far cheaper than buying a used car plus WOF, Rego, and Auckland petrol right away.",
        'choices': {
            'A': {'label': 'Go register AT HOP Card & Leverage the NZ$50 Weekly Fare Limit', 'summary': 'Na so e go be: predictable transit budget with zero car-repair shocks.'},
            'B': {'label': 'Pair AT HOP With Occasional Shared Ride on Storm Days', 'summary': 'Na so e go be: good comfort at modest extra cost.'},
            'C': {'label': 'Go buy Cheap Uninspected Used Car Sharp-sharp', 'summary': 'Dey trigger surprise WOF repairs, Rego, and insurance bills.'},
        },
    },
    'nz_akl_05_damp_winter_flat_dehumidifier': {
        'title': 'June–August Wet Auckland Winter & Dehumidifier / Power Bill Wahala & Move',
        'description': "For ground: Auckland's rainy Southern Hemisphere winter (June–August) brings chilly dampness inside older timber houses - making a dehumidifier and warm bedding essential for health.",
        'choices': {
            'A': {'label': 'Buy Kmart Thermal Layers + Energy-Efficient Dehumidifier', 'summary': 'Dey keep room dry, healthy, and cheaper to heat.'},
            'B': {'label': 'Cross-check Healthy Homes Heating Standard With Landlord', 'summary': 'Na so e go be: ensures legal heat pump is working properly.'},
            'C': {'label': 'Leave Portable Fan Heater All Night If you no get Ventilation', 'summary': 'Dey push up NZD power bills and condensation.'},
        },
    },
    'nz_akl_06_gp_enrolment_and_acc_cover': {
        'title': 'Auckland GP Waka go vs. New Zealand ACC Accident Coverage',
        'description': "As New Zealand's ACC covers accidental injuries for everyone (even visitors), everyday GP illness visits cost NZ$60–NZ$110+ for non-enrolled temporary visa holders.",
        'choices': {
            'A': {'label': 'Go use University/Insured GP Clinic & Submit ACC Collect If Injured', 'summary': 'Dey protect health with minimal out-of-pocket NZD spend.'},
            'B': {'label': 'Go pay Standard Walk-In GP Consultation Promptly', 'summary': 'Na so e go be: quick treatment with moderate fee.'},
            'C': {'label': 'Postpone Care Until After-Hours Urgent Clinic Needed', 'summary': 'Na so e go be: after-hours urgent clinics charge steep surcharges.'},
        },
    },
    'nz_akl_07_nigerian_community_auckland': {
        'title': 'Auckland Nigerian Community & 11-Hour Time-Zone Homesickness Wahala & Move',
        'description': 'For ground: Being 11–12 hours ahead of Lagos means family is asleep when your day peaks - linking up with the warm Nigerian community in Auckland (Mt Roskill / Albany) eases the distance.',
        'choices': {
            'A': {'label': 'Enter Auckland Nigerian Fellowship & Weekend Harbour Walk', 'summary': 'Na so e go be: recharges mood and builds trusted Kiwi-Nigerian network.'},
            'B': {'label': 'Plan Fixed Morning/Evening Video Calls With Lagos', 'summary': 'Dey keep home bonds warm around the 11-hour gap.'},
            'C': {'label': 'Chill Up Past 2 AM Nightly Calling Lagos', 'summary': 'Na so e go be: wrecks sleep schedule and spikes burnout.'},
        },
    },
    'nz_akl_08_family_remittance_nzd_ngn': {
        'title': 'Family Support Transfer From Auckland to Lagos Wahala & Move',
        'description': 'For ground: Family back home asks for assistance with an urgent bill in Nigeria - comparing low-fee NZD transfer corridors protects your weekly Auckland rent.',
        'choices': {
            'A': {'label': 'Wire Capped Support via Low-Fee Digital FX Provider', 'summary': 'Dey help family while preserving weekly rent buffer.'},
            'B': {'label': 'Wire Full Requested Sum Sharp-sharp', 'summary': 'Dey choke your Auckland survival cushion.'},
            'C': {'label': 'Fix Clear Quarterly Family Budget Expectations', 'summary': 'Dey protect long-term financial sanity.'},
        },
    },
    'nz_akl_09_student_20hr_cap_and_insurance': {
        'title': 'NZ Student Visa 20-Hour/Week Limit & Mandatory Student Insurance',
        'description': 'International students in New Zealand gats get approved medical/travel insurance and respect the 20-hour/week term-time work cap (full-time permitted during scheduled breaks).',
        'choices': {
            'A': {'label': 'Hustle Clean 20h/wk Campus/Retail Roster & Full-Time in Breaks', 'summary': 'Dey max out lawful NZD income with 100% visa compliance.'},
            'B': {'label': 'Collect Tertiary Student AT HOP Concession Discount', 'summary': 'Dey save 20% on daily Auckland transit sharp-sharp.'},
            'C': {'label': 'Hustle Cash-in-Hand Above 20 Hours During Term', 'summary': 'Fit bring Immigration NZ visa breach and exploitation.'},
        },
    },
    'nz_akl_10_student_summer_holiday_fulltime': {
        'title': 'Scheduled University Break Full-Time Hustle Sprint',
        'description': "During scheduled New Zealand university breaks, eligible full-time students fit legally work full-time hours at or above NZ's strong adult minimum wage (NZ$23+/hr) - supercharging savings.",
        'choices': {
            'A': {'label': 'Hustle Full-Time Break Shifts & Keep Surplus Into Take Reserve', 'summary': 'Dey build a multi-month Auckland survival buffer.'},
            'B': {'label': 'Collect Paid Degree-Relevant Summer Internship', 'summary': 'Na so e go be: combines NZD income with local Kiwi work experience.'},
            'C': {'label': 'Flex Entire Break Earnings on Holiday Travel', 'summary': 'Na so e go be: great scenery, zero added cushion.'},
        },
    },
    'nz_akl_11_job_hunter_aewv_accredited_filter': {
        'title': 'Accredited Employer Hustle Visa (AEWV) & Kiwi Experience Sort',
        'description': 'To sponsor a skilled migrant in New Zealand, an employer gats be INZ-Accredited with an approved Job Cross-check - filtering your Auckland job hunt early saves months of frustration.',
        'choices': {
            'A': {'label': 'Cross-check INZ Accredited Employer Tool Before Every single Application', 'summary': 'Dey focus energy solely on sponsors who can legally hire you.'},
            'B': {'label': 'Finish NZQA International Qualification Assessment (IQA)', 'summary': 'Dey make strong Green List / skilled residency eligibility.'},
            'C': {'label': 'Go apply Blindly to Non-Accredited Small Businesses', 'summary': 'Dey stretch unemployment while weekly rent ticks.'},
        },
    },
    'nz_akl_12_job_hunter_casual_shift_dip': {
        'title': 'Auckland Casual Temp Roster Dip Between Interviews Wahala & Move',
        'description': 'For ground: During a quiet fortnight in Auckland hospitality/logistics, casual temp shifts drop sharply while you await final interview feedback from a CBD corporate employer.',
        'choices': {
            'A': {'label': 'Go register With Second Temp Agency for Smooth Weekly Hours', 'summary': 'Dey keep weekly rent covered without panic.'},
            'B': {'label': 'Go use Quiet Days to Polish Case Study for Final Interview', 'summary': 'Na so e go be: raises conversion odds for permanent salaried role.'},
            'C': {'label': 'Over-stretch to Exhausting Night Shifts Before Final Interview', 'summary': 'Na so e go be: hurts interview performance and spikes stress.'},
        },
    },
    'nz_akl_13_worker_90day_trial_and_leave': {
        'title': 'New Zealand 90-Day Trial Period & 8% Holiday Go pay Accrual',
        'description': "For ground: Navigating your Auckland employer's initial 90-day trial period cleanly secures your AEWV stability and builds New Zealand's generous 4 weeks of statutory annual leave.",
        'choices': {
            'A': {'label': 'Sync Weekly Cross-check-Ins With Manager & Drop Early Wins', 'summary': 'Dey clear probation with strong goodwill and low stress.'},
            'B': {'label': 'Enter Team Friday Socials to Grow Kiwi Workplace Rapport', 'summary': 'Na so e go be: cultural fit matters enormously in New Zealand teams.'},
            'C': {'label': 'Hustle Isolated Long Hours If you no get Asking Clarifying Questions', 'summary': 'Na so e go be: raises miscommunication and burnout risk.'},
        },
    },
    'nz_akl_14_worker_green_list_bonus_review': {
        'title': 'Annual Salary Band Check & Relocation Settling Reimbursement',
        'description': 'For ground: Following a strong first 6 months in Auckland, your employer processes a settling-in reimbursement or mid-year performance bonus - lifting your NZD reserve.',
        'choices': {
            'A': {'label': 'Hold Bonus Straight Into High-Interest NZ Term/Notice Account', 'summary': 'Dey build serious long-term relocation wealth.'},
            'B': {'label': 'Go use Portion for Residency Document Prep & Keep Remainder', 'summary': 'Na so e go be: invests directly in permanent NZ future.'},
            'C': {'label': 'Flex Entire Payout on Impulse Step up', 'summary': 'Na so e go be: short-term thrill with no buffer added.'},
        },
    },
    'nz_akl_15_ird_automatic_tax_refund': {
        'title': 'Inland Revenue (IRD) Automatic End-of-Year Tax Refund Wahala & Move',
        'description': "As you arrived mid-tax-year (NZ tax year ends 31 March), Inland Revenue's automatic income-tax assessment calculates overpaid PAYE and deposits a clean refund directly into your NZ bank account.",
        'choices': {
            'A': {'label': 'Verify Keep Account in myIR & Hold Refund in Emergency Sponsor', 'summary': 'Na so e go be: smooth automatic NZD boost with zero hassle.'},
            'B': {'label': 'Go use Refund to Offset Winter Power & Grocery Costs', 'summary': 'Dey keep monthly living costs comfortable.'},
            'C': {'label': 'Drop Keep Details Unverified in myIR Portal', 'summary': 'Dey delay automatic refund payout unnecessarily.'},
        },
    },
}
