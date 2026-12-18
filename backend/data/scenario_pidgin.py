"""
Complete Nigerian Pidgin localization catalog for all 120 Stage 7A country-specific scenarios.

Quality & consistency guidelines:
- Natural, readable, dignified Nigerian Pidgin used across Lagos and diaspora communities.
- Retains accurate statutory terms, official agency names, visa categories, tax codes, and currency figures
  (explaining unfamiliar official terms cleanly in Pidgin where helpful).
- Strictly decoupled from financial math, eligibility rules, and deterministic event scheduling.
"""

from __future__ import annotations

from typing import Dict, TypedDict


class ChoicePidgin(TypedDict):
    label: str
    summary: str


class ScenarioPidgin(TypedDict):
    title: str
    description: str
    choices: Dict[str, ChoicePidgin]


SCENARIO_PIDGIN: Dict[str, ScenarioPidgin] = {
    # =========================================================================
    # MANCHESTER, UNITED KINGDOM (uk_man_01 .. uk_man_15)
    # =========================================================================
    "uk_man_01_evisa_share_code_delay": {
        "title": "UKVI eVisa Share Code Delay When You Wan Collect House Key",
        "description": "Your Manchester letting agent need live GOV.UK Right to Rent Share Code before dem release key, but passport-link issue inside your UKVI account hold am back for some days.",
        "choices": {
            "A": {
                "label": "Extend Short-Stay & Push UKVI Matter",
                "summary": "Pay for extra hotel/Airbnb nights while you dey sort UKVI account link online.",
            },
            "B": {
                "label": "Crash With Naija Person Small Time",
                "summary": "Pause hotel spending and waka from friend place while Share Code clear.",
            },
            "C": {
                "label": "Ask Landlord to Use Home Office Checking Service",
                "summary": "Tell agent make dem verify your status via Home Office Landlord Checking Service.",
            },
        },
    },
    "uk_man_02_council_tax_student_exemption": {
        "title": "Manchester Council Tax Bill Land Before Student Exemption Ready",
        "description": "Manchester City Council send full monthly Council Tax bill come your flat because your university student-status letter never reach dem portal.",
        "choices": {
            "A": {
                "label": "Submit Student Exemption or 25% Single Discount",
                "summary": "Upload your school letter or apply for 25% solo-tenant discount sharp-sharp.",
            },
            "B": {
                "label": "Pay First Month While Paper Dey Process",
                "summary": "Clear first bill make reminder letter no come, then collect credit back later.",
            },
            "C": {
                "label": "Leave Letter Until Dem Send Warning",
                "summary": "Ignore first demand letter and risk losing monthly instalment plan.",
            },
        },
    },
    "uk_man_03_hmrc_emergency_tax": {
        "title": "HMRC Emergency Tax (0T/BR) Chop Your First UK Payslip",
        "description": "Your first Manchester salary drop before your National Insurance Number and HMRC starter form balance, so dem cut heavy temporary Emergency Tax.",
        "choices": {
            "A": {
                "label": "Update Your HMRC Personal Tax Account",
                "summary": "Confirm your job details online with HMRC make next payroll refund the extra tax.",
            },
            "B": {
                "label": "Use Emergency Buffer Cover Month-1 Bills",
                "summary": "Manage Naira-to-Pound reserve pay bills while you wait for payroll adjustment.",
            },
            "C": {
                "label": "Pick Up Extra Legal Shifts Sharp-Sharp",
                "summary": "Work extra hours inside your visa limit to cover the cash shortfall.",
            },
        },
    },
    "uk_man_04_deposit_scheme_check": {
        "title": "Check Say Your 5-Week Rent Deposit Enter Govt Escrow Scheme",
        "description": "Under England Tenant Fees Act, refundable deposit no fit pass 5 weeks rent, and landlord must lock am inside approved scheme (DPS, MyDeposits, or TDS) within 30 days.",
        "choices": {
            "A": {
                "label": "Confirm Deposit Paperwork & Govt Scheme Info",
                "summary": "Confirm TDS/DPS registration within 30 days make your refund safe later.",
            },
            "B": {
                "label": "Use Zero-Deposit Insurance Option",
                "summary": "Reduce heavy upfront cash by paying non-refundable insurance fee.",
            },
            "C": {
                "label": "Skip Move-In Inventory Pictures",
                "summary": "Save time on arrival day, but risk unfair deposit deduction when you pack out.",
            },
        },
    },
    "uk_man_05_winter_energy_cap_spike": {
        "title": "Manchester Winter Cold & Ofgem Energy Price Cap Jump",
        "description": "Heavy winter cold and rain for Manchester push gas and light usage up inside old brick houses just as Ofgem quarterly energy price cap reset.",
        "choices": {
            "A": {
                "label": "Leave Heater Steady & Absorb the Bill",
                "summary": "Prevent wall damp/mould and protect your health even though monthly bill go rise.",
            },
            "B": {
                "label": "Submit Meter Reading & Time Your Heater",
                "summary": "Stop inflated estimated bills and run heat mostly for peak cold hours.",
            },
            "C": {
                "label": "Off Heater Well-Well to Save Cash",
                "summary": "Cut utility spend, but damp condensation and cold sickness fit show.",
            },
        },
    },
    "uk_man_06_bee_network_commute_pass": {
        "title": "Manage Bee Network Bus & Metrolink Transport Money",
        "description": "Daily contactless tap between South Manchester, campus, and Salford Quays dey chop money fast unless you lock Bee Network weekly or monthly pass.",
        "choices": {
            "A": {
                "label": "Buy Monthly Bee Network Pass",
                "summary": "Lock steady capped monthly transport budget without surprise.",
            },
            "B": {
                "label": "Use Pay-As-You-Go Contactless Tap",
                "summary": "Better flexibility if you dey work hybrid or go campus few days.",
            },
            "C": {
                "label": "Waka & Ride Bicycle Inside Manchester Rain",
                "summary": "Save transport money well, though wet-weather waka go tire you.",
            },
        },
    },
    "uk_man_07_nhs_gp_and_dental_access": {
        "title": "NHS GP Registration & Private Dentist Wahala for Toothache",
        "description": "Registering with Manchester GP free under your IHS cover, but finding NHS dentist wey dey accept new adult patient hard when wicked toothache suddenly catch you.",
        "choices": {
            "A": {
                "label": "Pay Private Emergency Dentist for Manchester",
                "summary": "Sort pain same day sharp-sharp at higher out-of-pocket pound bill.",
            },
            "B": {
                "label": "Call NHS 111 Ask Urgent Dentist Slot",
                "summary": "Pay lower NHS Band fee, even though waiting queue fit take time.",
            },
            "C": {
                "label": "Manage With Pharmacy Painkillers Small Time",
                "summary": "Hold your cash for now, but risk the toothache growing worse.",
            },
        },
    },
    "uk_man_08_student_20hr_work_cap": {
        "title": "UK Student Visa 20-Hour Term-Time Work Rule Warning",
        "description": "Your Manchester warehouse or care manager offer you extra overtime during school term, but passing your Student visa 20-hour weekly cap fit spoil your visa.",
        "choices": {
            "A": {
                "label": "Hold Line Strictly at 20 Hours/Week",
                "summary": "Reject excess term shifts to keep your UK immigration record clean.",
            },
            "B": {
                "label": "Shift Full-Time Hours to Official Holiday",
                "summary": "Agree to take heavy shifts only inside university official vacation dates.",
            },
            "C": {
                "label": "Apply Higher-Pay Campus Role (Within 20 Hrs)",
                "summary": "Find better hourly student ambassador or lab work inside legal limit.",
            },
        },
    },
    "uk_man_09_uk_credit_history_barrier": {
        "title": "No UK Credit Score Make Landlord Ask Upfront Rent or Guarantor",
        "description": "Because you never get UK credit history or UK guarantor, Manchester landlord ask for months of rent upfront or third-party guarantor company.",
        "choices": {
            "A": {
                "label": "Use School/Employer Letter & Negotiate Monthly Pay",
                "summary": "Present CAS, job offer, and bank statement so landlord allow monthly rent.",
            },
            "B": {
                "label": "Pay Approved Rent Guarantor Company",
                "summary": "Pay guarantor fee instead of locking 6 months Naira savings down at once.",
            },
            "C": {
                "label": "Start With Verified SpareRoom or Student Hall",
                "summary": "Build UK address and bank history first before signing solo flat.",
            },
        },
    },
    "uk_man_10_uk_bank_proof_of_address": {
        "title": "High-Street Bank Proof-of-Address Loop When You Land",
        "description": "Big UK bank want utility bill or tenancy agreement before dem open account, while letting agent want UK bank direct debit before giving you flat.",
        "choices": {
            "A": {
                "label": "Open UK Digital Bank First With Passport",
                "summary": "Use passport and eVisa get UK sort code and account number sharp-sharp.",
            },
            "B": {
                "label": "Collect Official School/Employer Bank Letter",
                "summary": "Carry university or workplace introduction letter go high-street branch.",
            },
            "C": {
                "label": "Keep Spending From Nigerian Dom Card",
                "summary": "Absorb higher foreign exchange conversion charges while you wait.",
            },
        },
    },
    "uk_man_11_naira_fx_remittance_pressure": {
        "title": "Urgent Lagos Hospital Billing Meet Naira/Pound FX Swing",
        "description": "Family back for Lagos get urgent hospital bill and ask you for pounds support just as NGN/GBP exchange spread widen for transfer apps.",
        "choices": {
            "A": {
                "label": "Send Full Requested Money via Licensed IMTO",
                "summary": "Solve family urgency immediately, though your GBP runway go drop well.",
            },
            "B": {
                "label": "Send Part Inside Budget & Explain UK Expenses",
                "summary": "Support home strictly within your monthly remittance limit.",
            },
            "C": {
                "label": "Share the Bill With Other Relatives",
                "summary": "Join hand with siblings so rent money no go finish for one person head.",
            },
        },
    },
    "uk_man_12_manchester_winter_homesickness": {
        "title": "4 PM Winter Darkness & Diaspora Loneliness for Manchester",
        "description": "Weeks of grey Manchester rain and 4 PM nightfall bring heavy fatigue and homesickness, dey slow down study and job applications.",
        "choices": {
            "A": {
                "label": "Link Up With Naija & Campus Community Groups",
                "summary": "Connect with local Nigerians for warmth, fellowship, and Naija food run.",
            },
            "B": {
                "label": "Use Free NHS Wellbeing / Student Support",
                "summary": "Book free campus/NHS support sessions and take daily Vitamin D.",
            },
            "C": {
                "label": "Lock Yourself Inside Room Grind Solo",
                "summary": "You no spend money, but isolation and mental stress go rise fast.",
            },
        },
    },
    "uk_man_13_hmrc_tax_refund": {
        "title": "HMRC PAYE Tax Refund Land After Tax Code Balance",
        "description": "After fixing your starter tax code and linking your National Insurance Number, HMRC refund overpaid PAYE money inside your payroll or bank.",
        "choices": {
            "A": {
                "label": "Lock Full Refund Inside 3-Month Emergency Reserve",
                "summary": "Strengthen your UK safety net against winter energy and rent shocks.",
            },
            "B": {
                "label": "Pre-Fund Annual Railcard & Proper Winter Gear",
                "summary": "Cut recurring commute fares and protect against cold weather.",
            },
            "C": {
                "label": "Split Between Savings & Home Support",
                "summary": "Boost emergency buffer and still help family small back home.",
            },
        },
    },
    "uk_man_14_graduate_or_skilled_role_offer": {
        "title": "Strong Manchester Tech / NHS / Engineering Permanent Offer",
        "description": "After months of UK-style CV tuning and networking around Northern Quarter and Salford Quays, better salaried contract finally land.",
        "choices": {
            "A": {
                "label": "Accept Offer & Keep Living Costs Lean",
                "summary": "Channel higher monthly salary straight to 3-month GBP emergency reserve.",
            },
            "B": {
                "label": "Negotiate Hybrid Remote Days",
                "summary": "Reduce weekly Bee Network fares and daily commute tiredness.",
            },
            "C": {
                "label": "Move Sharp-Sharp to Solo City-Centre Flat",
                "summary": "Upgrade comfort fast, though fixed monthly rent go jump high.",
            },
        },
    },
    "uk_man_15_university_hardship_or_merit_bursary": {
        "title": "Manchester University Cost-of-Living Grant or Paid Research Role",
        "description": "Your university open application for student hardship/cost-of-living support grant and paid departmental assistant jobs inside visa work hours.",
        "choices": {
            "A": {
                "label": "Apply With Full Budget & Bank Proof",
                "summary": "Submit clear bank statements for official university bursary review.",
            },
            "B": {
                "label": "Take Paid Campus Research Assistant Job",
                "summary": "Earn clean monthly pay while adding UK experience to your CV.",
            },
            "C": {
                "label": "Use Free Campus Pantry & Career Coaching",
                "summary": "Trim grocery spend and prepare well for Graduate route jobs.",
            },
        },
    },

    # =========================================================================
    # TORONTO, CANADA (ca_tor_01 .. ca_tor_15)
    # =========================================================================
    "ca_tor_01_sin_application_onboarding": {
        "title": "Service Canada SIN Card & '9'-Series Number Onboarding",
        "description": "You need your 9-digit Social Insurance Number from Service Canada before your first Toronto employer fit complete payroll and T4 tax reporting.",
        "choices": {
            "A": {
                "label": "Walk Enter Service Canada Office With Permit",
                "summary": "Collect SIN confirmation letter same day at Toronto Service Canada centre.",
            },
            "B": {
                "label": "Apply Online & Wait for Post Mail",
                "summary": "Skip office queue, but wait 10–15 working days for paper confirmation.",
            },
            "C": {
                "label": "Wait Until Job Offer Show First",
                "summary": "Risk slow HR onboarding once offer letter drop.",
            },
        },
    },
    "ca_tor_02_ohip_vs_uhip_coverage_gap": {
        "title": "OHIP Coverage Rules vs. Mandatory UHIP / Private Insurance Bridge",
        "description": "While PR holders and eligible full-time Ontario workers fit apply for OHIP immediately, students and temporary permit holders gats rely on UHIP or private bridge cover.",
        "choices": {
            "A": {
                "label": "Confirm Active OHIP or UHIP Coverage Sharp-Sharp",
                "summary": "Verify your provincial or school health plan before any clinic matter show.",
            },
            "B": {
                "label": "Buy Short-Term Private Bridge Insurance",
                "summary": "Protect yourself while waiting for full-time employment letter.",
            },
            "C": {
                "label": "Waka Without Health Cover While Job Hunting",
                "summary": "Save cash upfront, but Ontario hospital emergency bill fit wipe savings.",
            },
        },
    },
    "ca_tor_03_illegal_damage_deposit_demand": {
        "title": "Toronto Landlord Ask Extra Damage Deposit On Top LMR",
        "description": "During house hunting for North York or Scarborough, landlord ask separate damage deposit plus First & Last Month Rent - wey Ontario Residential Tenancies Act no allow.",
        "choices": {
            "A": {
                "label": "Stand on Ontario Standard Lease & Refuse Extra Fee",
                "summary": "Insist on Ontario Standard Form of Lease with legal Last Month Rent only.",
            },
            "B": {
                "label": "Leave Am & Find Registered Apartment Building",
                "summary": "Search few extra days to rent from compliant corporate landlord.",
            },
            "C": {
                "label": "Pay the Unlawful Deposit Under Pressure",
                "summary": "Lock room quick, but lose extra cash and face LTB recovery stress later.",
            },
        },
    },
    "ca_tor_04_ontario_hst_checkout_shock": {
        "title": "13% Ontario HST Tax & Tipping Culture Scatter Monthly Budget",
        "description": "Everyday Toronto buying - home setup, phone plan, eating out, winter coat - always add 13% Ontario Harmonized Sales Tax at checkout plus expected service tipping.",
        "choices": {
            "A": {
                "label": "Buy Tax-Exempt Basic Food & Cook at Home",
                "summary": "Focus on zero-HST staples from No Frills or FreshCo and cook steady.",
            },
            "B": {
                "label": "Buy Clean Second-Hand Furniture & Setup Items",
                "summary": "Use local resale groups for winter and room setup essentials.",
            },
            "C": {
                "label": "Keep Eating Out & Buying Brand-New Retail",
                "summary": "Carry continuous 13% HST plus 15–18% tipping extra cost.",
            },
        },
    },
    "ca_tor_05_canadian_experience_barrier": {
        "title": "'Canadian Experience' Filter & Licensing Verification Delay",
        "description": "Even with solid Naija career track record, Toronto recruiters dey filter unfamiliar companies or ask for formal ECA/provincial licence before full-time interviews.",
        "choices": {
            "A": {
                "label": "Join Free Ontario Newcomer Bridging Program",
                "summary": "Get govt-funded mentorship and Canadian-format CV coaching.",
            },
            "B": {
                "label": "Pick Up Survival Role While Doing Licensing",
                "summary": "Steady monthly cashflow while writing Ontario professional exams.",
            },
            "C": {
                "label": "Wait Strictly for Senior Role Without Network",
                "summary": "Keep full study focus, though CAD savings go burn faster.",
            },
        },
    },
    "ca_tor_06_subzero_winter_gear_and_heating": {
        "title": "Toronto -15°C Polar Vortex Gear & Winter Hydro/Heat Spike",
        "description": "January temperature drop pass -15°C, forcing proper waterproof snow boots and thermal parka alongside higher winter electricity and heating bills.",
        "choices": {
            "A": {
                "label": "Buy Solid Rated Snow Boots & Winter Parka Once",
                "summary": "Stay safe and healthy across freezing GTA sidewalks.",
            },
            "B": {
                "label": "Hunt End-of-Season / Outlet & Layer Clothes",
                "summary": "Save plenty CAD on winter gear while staying warm.",
            },
            "C": {
                "label": "Use Light Jacket & Take Uber Inside Snow",
                "summary": "Dodge coat spend now, but surge rideshare fares go chop account.",
            },
        },
    },
    "ca_tor_07_ttc_presto_commute_budget": {
        "title": "TTC & GO Transit PRESTO Commute Budget Planning",
        "description": "Staying inside cheaper GTA areas like Brampton, Mississauga, or Scarborough lower rent, but GO Transit + TTC PRESTO fares stack up if you no plan transfers.",
        "choices": {
            "A": {
                "label": "Use PRESTO With Ontario One Fare Transfer",
                "summary": "Stop double-paying when switching between GO Transit and TTC.",
            },
            "B": {
                "label": "Load Monthly TTC Pass or Student Pass",
                "summary": "Fix steady monthly transport cost if you commute almost daily.",
            },
            "C": {
                "label": "Add Rideshares Whenever Winter Delay Show",
                "summary": "Cut commute stress, though monthly transport bill go climb sharply.",
            },
        },
    },
    "ca_tor_08_student_off_campus_hours": {
        "title": "IRCC Study Permit Off-Campus Work Hour Limit",
        "description": "During regular school terms, your Canadian study permit cap off-campus weekly work hours under IRCC rules - so you must balance shift money and class time.",
        "choices": {
            "A": {
                "label": "Stay Strictly Under IRCC Weekly Hour Cap",
                "summary": "Protect your Post-Graduation Work Permit (PGWP) future.",
            },
            "B": {
                "label": "Add Legal On-Campus University Shift Hours",
                "summary": "Top up pay legally through campus jobs outside off-campus cap.",
            },
            "C": {
                "label": "Work Full-Time During Official Scheduled Breaks",
                "summary": "Stack CAD reserve legally during school term holidays.",
            },
        },
    },
    "ca_tor_09_canadian_credit_card_build": {
        "title": "Newcomer Bank Bundle & Building Canadian Credit History",
        "description": "Without Canadian credit score, renting next flat or getting phone contract hard; major Toronto banks offer newcomer accounts with starter credit cards.",
        "choices": {
            "A": {
                "label": "Open No-Fee Newcomer Account & Pay Card in Full",
                "summary": "Pay full statement every month to build clean Equifax/TransUnion score.",
            },
            "B": {
                "label": "Stick to Debit Card Only",
                "summary": "Zero credit card interest risk, though building Canadian credit go slow.",
            },
            "C": {
                "label": "Carry Credit Card Balance Cover Monthly Deficit",
                "summary": "Patch bills fast today, but heavy Canadian APR interest go accumulate.",
            },
        },
    },
    "ca_tor_10_dental_and_prescription_gap": {
        "title": "Dental & Prescription Drug Bills Outside OHIP Cover",
        "description": "Even when OHIP cover doctor visits, normal prescription medicine, eye glasses, and dental work no dey inside OHIP unless employer or student insurance cover am.",
        "choices": {
            "A": {
                "label": "Claim Through Student Union or Employer Plan",
                "summary": "Recover 70–80% cost via your supplemental health insurance.",
            },
            "B": {
                "label": "Use University or Community Dental Clinic",
                "summary": "Pay much smaller fee with supervised dental care.",
            },
            "C": {
                "label": "Pay Full Private Toronto Clinic Charge",
                "summary": "Quick treatment, immediate bite inside CAD savings.",
            },
        },
    },
    "ca_tor_11_diaspora_remittance_cad_ngn": {
        "title": "Lagos Sibling School Fees Request Meet Tight Toronto Buffer",
        "description": "Family back for Naija ask for urgent school fees support right when you still dey build your Toronto emergency cash reserve.",
        "choices": {
            "A": {
                "label": "Send Full Requested Amount Immediately",
                "summary": "Ease family worry sharp-sharp, though your rent cushion go shrink.",
            },
            "B": {
                "label": "Send Honest Partial Amount Inside Budget",
                "summary": "Help inside your real capacity and explain Canadian living costs.",
            },
            "C": {
                "label": "Pause Until Next Full-Time Paycheck Clear",
                "summary": "Protect Toronto rent first while managing expectations gently.",
            },
        },
    },
    "ca_tor_12_winter_isolation_and_community": {
        "title": "Long Freezing Toronto Winter & Solo Job-Hunt Fatigue",
        "description": "Months of biting windchill and sending online CVs solo drain your spirit compared to lively Lagos community life.",
        "choices": {
            "A": {
                "label": "Plug Into Nigerian-Canadian Tech & Church Circles",
                "summary": "Build warm job referrals and solid community support across GTA.",
            },
            "B": {
                "label": "Cook Naija Potluck Dinner With Few Friends",
                "summary": "Share small grocery cost and lift spirit with familiar food.",
            },
            "C": {
                "label": "Stay Isolated Sending Applications 12 Hrs Daily",
                "summary": "Spend zero dollars, but burnout and stress go climb sharp-sharp.",
            },
        },
    },
    "ca_tor_13_cra_gst_hst_and_trillium_credit": {
        "title": "CRA GST/HST Credit & Ontario Trillium Rebate Enter Account",
        "description": "Because you file your Canadian newcomer tax return with CRA, tax-free quarterly GST/HST and monthly Ontario Trillium Benefit money start dropping.",
        "choices": {
            "A": {
                "label": "Move Full Rebate Straight to Emergency Fund",
                "summary": "Build your post-Year-1 three-month CAD safety reserve.",
            },
            "B": {
                "label": "Use Rebate Offset Hydro & PRESTO Pass",
                "summary": "Reduce recurring monthly Toronto utility and commute pressure.",
            },
            "C": {
                "label": "Pay for Licensing / Certification Exam Fee",
                "summary": "Speed up your Canadian credential approval.",
            },
        },
    },
    "ca_tor_14_canadian_career_breakthrough": {
        "title": "Full-Time Toronto Salaried Role With Extended Dental/Drug Benefits",
        "description": "One referral from Toronto networking meetup convert to full-time bi-weekly CAD salary with employer dental and prescription insurance.",
        "choices": {
            "A": {
                "label": "Lock Offer & Maintain Modest GTA Rent",
                "summary": "Grow 3-month emergency fund fast while income step up.",
            },
            "B": {
                "label": "Activate Employer RRSP Match & Health Plan",
                "summary": "Collect employer retirement matching and cut out-of-pocket medical bills.",
            },
            "C": {
                "label": "Upgrade to Downtown Condo Near Union Station",
                "summary": "Save commute time, but monthly fixed rent go jump heavily.",
            },
        },
    },
    "ca_tor_15_lmr_interest_and_coop_grant": {
        "title": "Paid Co-op Placement or University Student Bursary Approved",
        "description": "Your Toronto college or university approve paid co-op placement or international student bursary, adding steady legal fuel to your cash runway.",
        "choices": {
            "A": {
                "label": "Take Paid Co-op & Save Extra Earnings",
                "summary": "Gain Canadian work history while funding next term rent.",
            },
            "B": {
                "label": "Push Bursary Straight Into Tuition Balance",
                "summary": "Reduce pressure of converting Naira to CAD for school fees.",
            },
            "C": {
                "label": "Combine With Campus Career Mentorship",
                "summary": "Set up strong full-time conversion before graduation.",
            },
        },
    },

    # =========================================================================
    # BERLIN, GERMANY (de_ber_01 .. de_ber_15)
    # =========================================================================
    "de_ber_01_anmeldung_appointment_bottleneck": {
        "title": "Bürgeramt Anmeldung Slot Queue & Landlord Wohnungsgeberbestätigung",
        "description": "You get 14 days to register Berlin address, but Bürgeramt appointments choke for weeks - or temporary sublet landlord refuse to sign Wohnungsgeberbestätigung.",
        "choices": {
            "A": {
                "label": "Refresh Berlin.de Early Morning for Cancellations",
                "summary": "Catch free same-week slot inside any Berlin district Bürgeramt.",
            },
            "B": {
                "label": "Move Into Verified WG With Proper Anmeldung",
                "summary": "Pay small extra rent for proper landlord confirmation letter.",
            },
            "C": {
                "label": "Remain Inside Informal Sublet Without Anmeldung",
                "summary": "Delay your Steuer-ID and risk landing inside Tax Class VI payroll.",
            },
        },
    },
    "de_ber_02_steuerklasse_vi_payroll": {
        "title": "Tax Class VI (Steuerklasse VI) Heavy Cut Before Steuer-ID Drop",
        "description": "Your Berlin company run first payroll before your 11-digit Steuer-ID post arrive from BZSt, putting you temporarily inside Germany highest tax bracket (Steuerklasse VI).",
        "choices": {
            "A": {
                "label": "Go Local Finanzamt Collect Steuer-ID Printout",
                "summary": "Give HR sharp-sharp make next month payroll fix to Tax Class I.",
            },
            "B": {
                "label": "Cover Month-1 Bills From Arrival Buffer",
                "summary": "Absorb temporary cut now while HR payroll refund excess next cycle.",
            },
            "C": {
                "label": "Wait Till Year-End Annual Tax Filing",
                "summary": "Carry lower net pay for months before reclaiming tax refund.",
            },
        },
    },
    "de_ber_03_rundfunkbeitrag_letter": {
        "title": "Beitragsservice Rundfunkbeitrag Household Radio/TV Bill Drop",
        "description": "Shortly after Anmeldung, ARD ZDF Deutschlandradio Beitragsservice send letter demanding the mandatory per-apartment broadcasting fee.",
        "choices": {
            "A": {
                "label": "Link With Flatmate's Existing Beitragsnummer",
                "summary": "Split the one household fee across everybody inside your Berlin WG.",
            },
            "B": {
                "label": "Register Solo Flat via SEPA Direct Debit",
                "summary": "Pay clean monthly/quarterly to avoid late penalties on solo flat.",
            },
            "C": {
                "label": "Ignore the German Envelope",
                "summary": "Allow backdated charges and warning surcharge pile up.",
            },
        },
    },
    "de_ber_04_mietkaution_three_instalments": {
        "title": "Berlin 3-Month Kaltmiete Deposit (Mietkaution) Squeeze",
        "description": "You finally see long-term Berlin flat, and landlord ask 3 months cold rent Mietkaution upfront - even though German law BGB §551 allow you pay am in 3 monthly parts.",
        "choices": {
            "A": {
                "label": "Use BGB §551 Right Pay in 3 Monthly Parts",
                "summary": "Spread deposit across Months 1–3 so arrival cash no go finish.",
            },
            "B": {
                "label": "Pay Full Mietkaution Once Into Protected Account",
                "summary": "Clear deposit completely upfront if your EUR reserve strong.",
            },
            "C": {
                "label": "Use Commercial Deposit Guarantee Insurance",
                "summary": "Keep arrival cash free while paying yearly insurance fee.",
            },
        },
    },
    "de_ber_05_gkv_health_insurance_setup": {
        "title": "Mandatory Krankenversicherung (GKV) Backdated Premium Check",
        "description": "German health cover compulsory from Day 1 of stay; gap between arrival travel insurance and public GKV registration fit trigger backdated contributions.",
        "choices": {
            "A": {
                "label": "Enroll Sharp-Sharp With Public GKV (e.g. TK/AOK)",
                "summary": "Clear university, employer, and LEA Ausländerbehörde checks cleanly.",
            },
            "B": {
                "label": "Confirm HR Submitted Your GKV & Social Number",
                "summary": "Verify employer payroll link your health fund without gap.",
            },
            "C": {
                "label": "Delay Changing From Travel Insurance",
                "summary": "Risk backdated monthly premium bills and residence permit delay.",
            },
        },
    },
    "de_ber_06_nebenkosten_annual_reconciliation": {
        "title": "Annual Nebenkostenabrechnung (Winter Heating & Utility Settlement)",
        "description": "Berlin landlord send yearly Nebenkostenabrechnung comparing your monthly Warmmiete prepayments against real winter heating and water meter bills.",
        "choices": {
            "A": {
                "label": "Check Statement With Mieterverein Before Paying",
                "summary": "Confirm meter numbers and 12-month legal rule before paying balance.",
            },
            "B": {
                "label": "Pay Verified Bill & Adjust Monthly Prepayment",
                "summary": "Stop big lump-sum surprise next year.",
            },
            "C": {
                "label": "Fight Bill Without Checking Meter Readings",
                "summary": "Create avoidable landlord trouble and reminder fees.",
            },
        },
    },
    "de_ber_07_deutschlandticket_subscription": {
        "title": "BVG Deutschlandticket Subscription & 10th-of-Month Cancel Rule",
        "description": "Deutschlandticket cover all Berlin U-Bahn, S-Bahn, trams, and regional German trains - but e dey auto-renew monthly unless you cancel by the 10th.",
        "choices": {
            "A": {
                "label": "Activate Deutschlandticket / Student Semesterticket",
                "summary": "Cover Berlin and whole-Germany regional rail under one flat fare.",
            },
            "B": {
                "label": "Ask Company Give You Jobticket Discount",
                "summary": "Cut monthly transport cost further with employer tax-free support.",
            },
            "C": {
                "label": "Buy Single BVG Tickets Every Day",
                "summary": "Spend plenty more per week if you dey move daily.",
            },
        },
    },
    "de_ber_08_german_language_job_barrier": {
        "title": "B1/B2 German Language Requirement Shrink Non-Tech Job Pool",
        "description": "Tech startups for Berlin dey hire in English, but plenty German companies, clinics, and offices ask B1/B2 German before dem move forward.",
        "choices": {
            "A": {
                "label": "Join Subsidized VHS Evening German Class",
                "summary": "Build B1/B2 certificate affordably while searching for roles.",
            },
            "B": {
                "label": "Target English-First Berlin Startups Strictly",
                "summary": "Save tuition money, though competition inside English pool tight.",
            },
            "C": {
                "label": "Pay Intensive Private German School",
                "summary": "Learn faster at steeper upfront EUR cost.",
            },
        },
    },
    "de_ber_09_student_140_full_days_rule": {
        "title": "German Student 140 Full-Day / Werkstudent Legal Limit",
        "description": "Non-EU students inside Berlin fit work 140 full days (or 280 half days / 20 hrs/wk in lecture weeks) each year - track days well to protect permit renewal.",
        "choices": {
            "A": {
                "label": "Target 20-Hr/Week Werkstudent Role",
                "summary": "Build real German career CV with lower student social deductions.",
            },
            "B": {
                "label": "Do Light Minijob Alongside Heavy Lectures",
                "summary": "Keep school grades strong and stay well inside visa rules.",
            },
            "C": {
                "label": "Live Strictly on Sperrkonto Monthly Release",
                "summary": "Avoid shift fatigue while managing blocked-account payout tightly.",
            },
        },
    },
    "de_ber_10_sperrkonto_monthly_release_timing": {
        "title": "Blocked Account (Sperrkonto) Activation & First Payout Delay",
        "description": "Releasing your Sperrkonto monthly payout need passport check plus active German IBAN, leaving 2–3 weeks arrival cash gap.",
        "choices": {
            "A": {
                "label": "Open Digital SEPA IBAN Account on Day 1",
                "summary": "Receive first Sperrkonto payout inside few days after landing.",
            },
            "B": {
                "label": "Carry Separate 3-Week Arrival Buffer Cash/Card",
                "summary": "Pay groceries and BVG pass smoothly without panicking.",
            },
            "C": {
                "label": "Wait for Traditional Branch Paper IBAN",
                "summary": "Endure 3+ weeks payout delay and tight cash pressure.",
            },
        },
    },
    "de_ber_11_diaspora_remittance_eur_ngn": {
        "title": "Urgent Naija Family Support Meet Berlin SEPA Standing Orders",
        "description": "Relatives back for Nigeria ask for Euro transfer inside same week your Berlin Warmmiete and GKV health contribution debit via SEPA.",
        "choices": {
            "A": {
                "label": "Send Everything Dem Ask",
                "summary": "Solve home need sharp-sharp while squeezing Berlin grocery spend.",
            },
            "B": {
                "label": "Protect SEPA Rent First & Send Capped Support",
                "summary": "Make sure landlord and GKV standing orders never bounce.",
            },
            "C": {
                "label": "Explain Berlin Tax & Rent Reality Clearly",
                "summary": "Shift transfer date until next salary drop.",
            },
        },
    },
    "de_ber_12_berlin_bureaucracy_and_winter_blues": {
        "title": "German Paper Mail Pile-Up & Grey Berlin Winter Stress",
        "description": "Long German official letters from Finanzamt, insurance, and landlord stack up under grey skies, bringing heavy administrative pressure.",
        "choices": {
            "A": {
                "label": "Visit Berlin Welcome Center & Translate Early",
                "summary": "Reply every official German letter before deadline fees show.",
            },
            "B": {
                "label": "Attend Nigerian-German Community Meetup",
                "summary": "Share practical survival tips and recharge with peers.",
            },
            "C": {
                "label": "Leave Unopened Letters on Table",
                "summary": "Miss reply deadlines and attract avoidable penalty charges.",
            },
        },
    },
    "de_ber_13_finanzamt_tax_refund": {
        "title": "Finanzamt Tax Refund (Steuererklärung) Enter Account via ELSTER",
        "description": "Filing your partial-year German tax return - claiming relocation Umzugskosten and Tax Class VI overpayment - trigger solid Finanzamt refund.",
        "choices": {
            "A": {
                "label": "File via ELSTER & Save Full Refund",
                "summary": "Collect overpaid tax straight into emergency reserve.",
            },
            "B": {
                "label": "Use Lohnsteuerhilfeverein Tax Help Association",
                "summary": "Pay small annual fee make expert claim all legal deductions.",
            },
            "C": {
                "label": "Clear Remaining Mietkaution Parts With Refund",
                "summary": "Remove monthly deposit payment stress early.",
            },
        },
    },
    "de_ber_14_eu_blue_card_salary_step_up": {
        "title": "Cleared 6-Month Probezeit & EU Blue Card Career Stability",
        "description": "You pass Germany's 6-month Probezeit probation cleanly, unlocking permanent job security, salary uplift, and faster EU Blue Card / PR path.",
        "choices": {
            "A": {
                "label": "Keep Lean WG/Flat & Build 3-Month Cushion",
                "summary": "Lock solid long-term financial safety.",
            },
            "B": {
                "label": "Negotiate Employer Deutschlandticket Jobticket",
                "summary": "Save tax-free money on Berlin monthly transport.",
            },
            "C": {
                "label": "Target B1 German Exam for Faster Niederlassungserlaubnis",
                "summary": "Shorten permanent residency timeline cleanly.",
            },
        },
    },
    "de_ber_15_daad_or_deutschlandstipendium": {
        "title": "€300/Month Deutschlandstipendium or Paid HiWi Research Role",
        "description": "Strong grades at your Berlin university qualify you for €300/month Deutschlandstipendium merit grant or paid department HiWi assistant role.",
        "choices": {
            "A": {
                "label": "Apply for Deutschlandstipendium Grant",
                "summary": "Get €300/month support without cutting into lecture time.",
            },
            "B": {
                "label": "Accept Departmental HiWi Student Contract",
                "summary": "Earn clean monthly salary plus professor recommendation.",
            },
            "C": {
                "label": "Save Full Award Into Winter Nebenkosten Buffer",
                "summary": "Protect against end-of-year heating settlement bills.",
            },
        },
    },

    # =========================================================================
    # HOUSTON, UNITED STATES (us_hou_01 .. us_hou_15)
    # =========================================================================
    "us_hou_01_ssn_and_credit_deposit_wall": {
        "title": "Zero US Credit Score Make Houston Apartment Ask Bigger Deposit",
        "description": "Without US FICO credit score or SSN record yet, Houston apartment leasing office ask bigger refundable deposit or third-party guarantor.",
        "choices": {
            "A": {
                "label": "Show Offer Letter / I-20 & Negotiate Standard Deposit",
                "summary": "Use income proof and bank statements to drop extra deposit demand.",
            },
            "B": {
                "label": "Start With Furnished Room Near Med Center / Alief",
                "summary": "Skip heavy solo lease deposit while building US credit score.",
            },
            "C": {
                "label": "Buy Non-Refundable Surety Bond Fee",
                "summary": "Pay small upfront today, though you no go get deposit refund later.",
            },
        },
    },
    "us_hou_02_texas_car_and_auto_insurance": {
        "title": "Houston Motor Dependency, Texas Driver Licence & New-Driver Insurance",
        "description": "Outside METRORail corridor, Houston wide highways hard without car - and drivers with zero prior US insurance history face steep initial Texas auto premiums.",
        "choices": {
            "A": {
                "label": "Stay Near METRORail / Bus First 6 Months",
                "summary": "Use METRO Q Card and wait until salary settle before buying car.",
            },
            "B": {
                "label": "Get Texas DPS Licence & Reliable Used Car",
                "summary": "Reach wider Houston jobs while carrying monthly insurance and fuel.",
            },
            "C": {
                "label": "Use Uber/Lyft Everywhere Across Houston",
                "summary": "Avoid car purchase upfront, but daily rideshares go chop USD fast.",
            },
        },
    },
    "us_hou_03_health_insurance_deductible_bill": {
        "title": "US Health Insurance Deductible Shock After Urgent Care Clinic",
        "description": "Even with active school or employer health insurance, urgent-care visit and lab tests in Houston leave you with deductible bill before full insurer cover kick in.",
        "choices": {
            "A": {
                "label": "Verify In-Network Billing & Ask 0% Payment Plan",
                "summary": "Check EOB coding mistakes and split verified bill interest-free.",
            },
            "B": {
                "label": "Clear Deductible From HSA or Emergency Reserve",
                "summary": "Settle hospital invoice cleanly without affecting credit record.",
            },
            "C": {
                "label": "Ignore Medical Bill Until Collections Call",
                "summary": "Hold cash today, but damage your US credit file badly.",
            },
        },
    },
    "us_hou_04_ercot_summer_ac_and_hurricane_prep": {
        "title": "Houston Heatwave AC Light Bill & Gulf Hurricane Prep",
        "description": "Heavy Gulf Coast humidity force 24/7 air conditioning on Texas retail power market while Atlantic hurricane prep call for emergency supplies.",
        "choices": {
            "A": {
                "label": "Lock Fixed-Rate Plan on Power to Choose & Prep Kit",
                "summary": "Escape variable summer rate spikes and store storm essentials.",
            },
            "B": {
                "label": "Raise Thermostat & Run Ceiling Fans Afternoon",
                "summary": "Trim monthly kWh usage while staying cool safely.",
            },
            "C": {
                "label": "Stay on Month-to-Month Variable Power Plan",
                "summary": "Expose yourself to wild summer ERCOT electricity spikes.",
            },
        },
    },
    "us_hou_05_fica_withholding_check_for_f1": {
        "title": "7.65% FICA Payroll Tax Mistakenly Cut From F-1 Student Pay",
        "description": "You check your Houston campus or OPT payslip and see 7.65% FICA (Social Security + Medicare) deducted - even though nonresident F-1 students inside first 5 years normally exempt.",
        "choices": {
            "A": {
                "label": "Alert HR Payroll With I-20 & Request FICA Refund",
                "summary": "Make employer stop deduction and return over-withheld FICA tax.",
            },
            "B": {
                "label": "File IRS Form 843 If Employer No Fit Refund",
                "summary": "Reclaim FICA tax directly from the IRS.",
            },
            "C": {
                "label": "Leave the Wrong Deduction Alone",
                "summary": "Dash away 7.65% of legal student pay unnecessarily.",
            },
        },
    },
    "us_hou_06_ssn_eligibility_and_work_auth": {
        "title": "SSA Social Security Number Queue & Arrival Onboarding Lag",
        "description": "Waiting for Houston SSA appointment and physical SSN card slow down starter credit-card applications and some HR payroll systems.",
        "choices": {
            "A": {
                "label": "Apply at Houston SSA Office With I-94 & Permit",
                "summary": "Collect SSA receipt letter make HR start onboarding while card dey come.",
            },
            "B": {
                "label": "Confirm Employer Can Use Temporary Payroll ID",
                "summary": "Ensure first USD paycheck no delay under IRS guidance.",
            },
            "C": {
                "label": "Push SSA Visit Till Month 2",
                "summary": "Slow down bank setup, tax forms, and US credit building.",
            },
        },
    },
    "us_hou_07_irs_form_8843_and_1040nr": {
        "title": "April 15 IRS Nonresident Tax Season (Form 1040-NR / Form 8843)",
        "description": "US tax filing reach and normal resident tax apps no support Form 1040-NR - and even F-1 students with zero income must submit IRS Form 8843.",
        "choices": {
            "A": {
                "label": "Use School Nonresident Tax Software / VITA Clinic",
                "summary": "File clean Form 1040-NR and 8843 at low or zero cost.",
            },
            "B": {
                "label": "Hire CPA / Tax Preparer Who Know Nonresident Rules",
                "summary": "Pay filing fee for accuracy and proper tax-treaty deductions.",
            },
            "C": {
                "label": "Use Resident TurboTax App by Mistake",
                "summary": "Create wrong tax filing and future IRS amendment wahala.",
            },
        },
    },
    "us_hou_08_houston_sales_tax_and_tipping": {
        "title": "8.25% Houston Sales Tax & 15–20% Service Tipping Pressure",
        "description": "Texas charge 0% state income tax, but Houston 8.25% sales tax plus 15–20% tipping culture quietly swell monthly restaurant and retail bills.",
        "choices": {
            "A": {
                "label": "Cook Bulk With HEB & Southwest Houston Naija Markets",
                "summary": "Save heavily using tax-exempt groceries and Bissonnet/Alief food stores.",
            },
            "B": {
                "label": "Add 8.25% Tax + Tip Into Fixed Eating-Out Cap",
                "summary": "Stop end-of-month card bill surprise.",
            },
            "C": {
                "label": "Order DoorDash & Uber Eats Often",
                "summary": "Stack delivery fees, sales tax, and tips onto monthly spending.",
            },
        },
    },
    "us_hou_09_f1_opt_work_authorization_window": {
        "title": "F-1 CPT/OPT EAD Approval Timing & Unemployment Day Clock",
        "description": "Moving from school into full-time US work depend on fast USCIS OPT EAD approval - and post-completion OPT strictly count total unemployment days.",
        "choices": {
            "A": {
                "label": "Submit Form I-765 Early Inside 90-Day Window",
                "summary": "Save Premium Processing money while avoiding job start gap.",
            },
            "B": {
                "label": "Pay USCIS Premium Processing If Job Date Close",
                "summary": "Spend extra USD upfront to protect big salaried offer start date.",
            },
            "C": {
                "label": "Wait Till Last Minute Near Graduation",
                "summary": "Risk late EAD card and losing months of salary.",
            },
        },
    },
    "us_hou_10_h1b_or_employer_sponsorship_hurdle": {
        "title": "Visa Sponsorship Screening Inside Houston Hiring",
        "description": "Many mid-sized Houston firms decline candidates needing visa sponsorship, concentrating search on big Texas Medical Center, energy, and tech sponsors.",
        "choices": {
            "A": {
                "label": "Focus on Verified H-1B & Cap-Exempt TMC Employers",
                "summary": "Target hospitals, universities, and big sponsors around Houston.",
            },
            "B": {
                "label": "Tap Houston Nigerian Energy & Healthcare Networks",
                "summary": "Use warm community referrals inside nursing, oil/gas, and software.",
            },
            "C": {
                "label": "Send Blind Applications Without Filtering Sponsors",
                "summary": "Waste energy on automated rejections.",
            },
        },
    },
    "us_hou_11_diaspora_remittance_usd_ngn": {
        "title": "Naija Family Billing Arrive Before Houston Rent & Auto Insurance",
        "description": "Relatives back home feel say dollars equal automatic surplus, asking for urgent support right when Houston rent and car insurance debit.",
        "choices": {
            "A": {
                "label": "Send Full Money Dem Request",
                "summary": "Help family sharp-sharp while reducing your USD safety net.",
            },
            "B": {
                "label": "Send Fixed Monthly Remittance Cap",
                "summary": "Protect Houston rent, health deductible, and car cover first.",
            },
            "C": {
                "label": "Split Support With Other Diaspora Relatives",
                "summary": "Share home bills sustainably across family.",
            },
        },
    },
    "us_hou_12_suburban_isolation_vs_alief_community": {
        "title": "Sprawling Houston Isolation vs. Southwest Naija Community",
        "description": "Houston suburbs fit lonely without car - until you link up with Southwest Houston (Alief/Bissonnet/Sugar Land), one of the biggest Naija hubs outside Nigeria.",
        "choices": {
            "A": {
                "label": "Plug Into Houston Naija Tech & Faith Communities",
                "summary": "Find house leads, carpool partners, and authentic community energy.",
            },
            "B": {
                "label": "Shop Bulk Nigerian Staples Around Southwest Houston",
                "summary": "Cut monthly grocery spend and eat proper home food.",
            },
            "C": {
                "label": "Lock In Solo Working Extra Remote Hours",
                "summary": "Allow homesickness and burnout climb quietly.",
            },
        },
    },
    "us_hou_13_texas_zero_state_tax_savings": {
        "title": "Texas 0% State Income Tax Boost Your Net Take-Home Pay",
        "description": "Comparing your Houston payslip with friends for high-tax US states show strong extra net cash because Texas take zero state personal income tax.",
        "choices": {
            "A": {
                "label": "Auto-Save the Difference Into High-Yield USD Account",
                "summary": "Build 3–6 month Houston rent + hospital deductible reserve.",
            },
            "B": {
                "label": "Contribute to Capture Employer 401(k) Match",
                "summary": "Collect free retirement match from your company.",
            },
            "C": {
                "label": "Upgrade Car Note & Luxury Flat Immediately",
                "summary": "Chop away Texas tax advantage inside higher monthly bills.",
            },
        },
    },
    "us_hou_14_houston_career_offer_with_relocation": {
        "title": "Full-Time Houston Offer With Sign-On Bonus & Health Insurance",
        "description": "Your interview inside Houston's energy, medical, or tech corridor click into permanent salaried job with full benefits and sign-on bonus.",
        "choices": {
            "A": {
                "label": "Accept Offer & Fund Full Health Deductible Buffer",
                "summary": "Kill out-of-pocket medical shock risk from Day 1.",
            },
            "B": {
                "label": "Negotiate Relocation Cash & Flexible Start Date",
                "summary": "Cover apartment deposit and car setup expenses cleanly.",
            },
            "C": {
                "label": "Keep Modest Rent for First Full Year",
                "summary": "Stack USD savings fast while settling into career.",
            },
        },
    },
    "us_hou_15_graduate_assistantship_tuition_waiver": {
        "title": "Houston University GRA/GTA Stipend & In-State Tuition Waiver",
        "description": "Your department offer 20-hour/week Graduate Research or Teaching Assistantship with monthly stipend plus in-state tuition waiver.",
        "choices": {
            "A": {
                "label": "Accept GRA/GTA & Trigger Legal Campus SSN",
                "summary": "Unlock steady campus salary and Social Security Number eligibility.",
            },
            "B": {
                "label": "Pair With Summer CPT Internship Plan",
                "summary": "Maximize Year-1 USD income cleanly inside F-1 rules.",
            },
            "C": {
                "label": "Lock Tuition Savings Inside Emergency Buffer",
                "summary": "Protect against summer AC spikes and hospital deductibles.",
            },
        },
    },

    # =========================================================================
    # DUBAI, UAE (ae_dxb_01 .. ae_dxb_15)
    # =========================================================================
    "ae_dxb_01_emirates_id_banking_gate": {
        "title": "Emirates ID Biometrics Queue Hold Full Dubai Bank Account",
        "description": "While waiting for UAE medical fitness, visa stamping, and physical Emirates ID card, traditional Dubai banks hold full current account and cheque book.",
        "choices": {
            "A": {
                "label": "Check ICP Digital ID & Open Digital Bank",
                "summary": "Use UAE Pass digital ID activate regulated banking faster.",
            },
            "B": {
                "label": "Use Employer WPS Payroll Card / Salary Letter",
                "summary": "Collect first AED salary smoothly while card dey print.",
            },
            "C": {
                "label": "Keep Withdrawing From Nigerian Card",
                "summary": "Suffer heavy ATM and FX conversion fees during onboarding.",
            },
        },
    },
    "ae_dxb_02_ejari_and_postdated_cheques": {
        "title": "Dubai Annual Rent Cheques, Agent Commission & Ejari Registration",
        "description": "Renting proper Dubai flat need post-dated rent cheques (1–4 cheques/yr), security deposit, agency fee, and official DLD Ejari certificate.",
        "choices": {
            "A": {
                "label": "Negotiate 4-to-6 Cheques With Registered Ejari",
                "summary": "Break annual rent into quarterly cheques under legal Dubai protection.",
            },
            "B": {
                "label": "Use Licensed Monthly Hotel-Apartment First",
                "summary": "Dodge heavy cheque commitment while settling into Dubai.",
            },
            "C": {
                "label": "Enter Unregistered Partition Bedspace",
                "summary": "Save cash fast today, but eviction and zero-Ejari risk high.",
            },
        },
    },
    "ae_dxb_03_dewa_deposit_and_housing_fee": {
        "title": "DEWA Utility Deposit & 5% Dubai Municipality Housing Fee",
        "description": "Turning on light and water on new Ejari lease need refundable DEWA security deposit upfront plus recurring 5% Dubai Municipality housing fee monthly.",
        "choices": {
            "A": {
                "label": "Pay DEWA Deposit & Pick Chiller-Free Apartment",
                "summary": "Dodge separate Empower/Lootah district AC cooling charges in summer.",
            },
            "B": {
                "label": "Budget Extra for Separate District Cooling",
                "summary": "Plan monthly buffer for summer chiller bills on non-chiller-free flats.",
            },
            "C": {
                "label": "Sign Lease Without Checking AC Chiller Terms",
                "summary": "Risk heavy surprise summer cooling bills.",
            },
        },
    },
    "ae_dxb_04_iloe_mandatory_subscription": {
        "title": "Mandatory UAE ILOE Unemployment Insurance Deadline",
        "description": "Once you start work in Dubai, UAE law require you register inside Involuntary Loss of Employment (ILOE) scheme within 4 months or collect MoHRE fine.",
        "choices": {
            "A": {
                "label": "Pay Full Annual ILOE Plan on iloe.ae Sharp-Sharp",
                "summary": "Clear small annual fee, escape fines, and gain job-loss protection.",
            },
            "B": {
                "label": "Turn On Monthly ILOE Auto-Pay",
                "summary": "Stay compliant with tiny monthly AED deduction.",
            },
            "C": {
                "label": "Miss the 4-Month Registration Window",
                "summary": "Attract AED 400 MoHRE fine and block work permit renewal.",
            },
        },
    },
    "ae_dxb_05_dubai_mandatory_health_insurance": {
        "title": "Dubai Mandatory Health Insurance Network & Clinic Co-Pay Check",
        "description": "Dubai law require health cover for all residents, but basic Essential Benefits Plans get limited clinic networks and out-of-pocket co-pays.",
        "choices": {
            "A": {
                "label": "Verify In-Network DHA Clinic First",
                "summary": "Keep hospital co-pay tiny and stop rejected claims.",
            },
            "B": {
                "label": "Upgrade Insurance Tier (If Self-Sponsored)",
                "summary": "Pay higher annual premium make you enter wider Dubai hospitals.",
            },
            "C": {
                "label": "Walk Enter Out-of-Network Private Hospital",
                "summary": "Pay steep full cash invoice straight from wallet.",
            },
        },
    },
    "ae_dxb_06_rta_nol_metro_commute": {
        "title": "Dubai Metro RTA Nol Card Zones & Commute Heat Management",
        "description": "Staying inside Deira, Al Nahda, International City, or Sharjah border cut rent, though RTA Nol zone fares and summer heat commute fit add pressure.",
        "choices": {
            "A": {
                "label": "Load Monthly RTA Nol Pass Cover Your Zones",
                "summary": "Lock predictable Metro and bus spending every month.",
            },
            "B": {
                "label": "Use Pay-As-You-Go Silver Nol Card",
                "summary": "Good option if you get hybrid remote work days.",
            },
            "C": {
                "label": "Take Careem / Dubai Taxi Daily Inside Heat",
                "summary": "Stay cool door-to-door, though transport spend go shoot up fast.",
            },
        },
    },
    "ae_dxb_07_mohre_offer_and_scam_verification": {
        "title": "Job Offer Check & Fake Recruitment Visa-Fee Scam Alert",
        "description": "Inside Dubai job hunt, one agency ask you for upfront 'visa processing fee' - which illegal under UAE MoHRE labour law (employers pay visa fees).",
        "choices": {
            "A": {
                "label": "Check Offer Directly on MoHRE / Employer Portal",
                "summary": "Reject any agent demanding money for UAE employment visa.",
            },
            "B": {
                "label": "Report Agent & Apply Direct to Corporate Sites",
                "summary": "Protect your AED savings and target legitimate employers.",
            },
            "C": {
                "label": "Pay Fake Agent 'Processing Fee'",
                "summary": "Big chance to lose your AED runway to visa scam.",
            },
        },
    },
    "ae_dxb_08_visit_to_work_visa_runway_pressure": {
        "title": "Job-Seeker Entry Visa Countdown & Legal Status Renewal",
        "description": "Your visit or job-seeker visa expiry date dey close in before employment contract land - requiring legal extension so daily overstay fines no go start.",
        "choices": {
            "A": {
                "label": "Pay Lawful ICP/GDRFA Visa Extension Before Expiry",
                "summary": "Stay 100% legal inside UAE while closing job interviews.",
            },
            "B": {
                "label": "Push Direct Outreach & Take Bridge Offer",
                "summary": "Secure employer-sponsored residence visa fast.",
            },
            "C": {
                "label": "Overstay Visa Waiting on Verbal Promise",
                "summary": "Pile up daily ICP fines and risk immigration ban.",
            },
        },
    },
    "ae_dxb_09_student_part_time_permit_requirement": {
        "title": "Dubai University Student Part-Time Work NOC & Permit Check",
        "description": "To work part-time inside Dubai on university student visa, you must carry school NOC plus legal MoHRE or Free Zone student training permit.",
        "choices": {
            "A": {
                "label": "Get University NOC & Legal Part-Time Permit",
                "summary": "Work clean inside campus, retail, or Free Zone internships.",
            },
            "B": {
                "label": "Take Paid Free-Zone University Internship",
                "summary": "Earn steady AED and UAE experience under school sponsorship.",
            },
            "C": {
                "label": "Skip Part-Time Work & Guard Runway Tightly",
                "summary": "Focus full head on degree using arrival cash buffer.",
            },
        },
    },
    "ae_dxb_10_summer_heat_and_vat_grocery_budget": {
        "title": "45°C Dubai Summer Heat & 5% VAT Grocery/Delivery Pressure",
        "description": "From May to September, scorching outside heat drive AC usage up and tempt daily delivery apps with 5% UAE VAT stacked on every order.",
        "choices": {
            "A": {
                "label": "Buy Bulk at Value Hypermarkets (Viva/Lulu/Carrefour)",
                "summary": "Keep monthly food controlled and cut delivery surcharges.",
            },
            "B": {
                "label": "Cook Naija Food From Deira / Al Karama Markets",
                "summary": "Source yam, garri, and pepper affordably in Dubai.",
            },
            "C": {
                "label": "Order Talabat / Careem Food Almost Every Day",
                "summary": "Make food + delivery + VAT inflate monthly burn sharp-sharp.",
            },
        },
    },
    "ae_dxb_11_diaspora_remittance_aed_ngn": {
        "title": "Lagos Family Billing Land Same Quarter As Post-Dated Rent Cheque",
        "description": "People for home expect fast AED transfer from Dubai inside same quarter your post-dated apartment rent cheque suppose clear bank.",
        "choices": {
            "A": {
                "label": "Protect Rent Cheque Balance First & Cap Transfer",
                "summary": "Ensure UAE rent cheque never bounce while still helping home.",
            },
            "B": {
                "label": "Send Full Requested Money Sharp-Sharp",
                "summary": "Settle home urgency today, though cheque clearance go tight.",
            },
            "C": {
                "label": "Schedule Transfer Right After Monthly WPS Salary",
                "summary": "Time Naija remittance cleanly after monthly paycheck drop.",
            },
        },
    },
    "ae_dxb_12_fast_paced_expat_burnout": {
        "title": "Fast-Paced Dubai Hustle & Expat Transient Loneliness",
        "description": "Long work hours and everybody-dey-move expat lifestyle wear you out and make you miss genuine Naija community bond.",
        "choices": {
            "A": {
                "label": "Connect With Naija Professionals & Faith Circles",
                "summary": "Build solid friends and insider job leads across Dubai.",
            },
            "B": {
                "label": "Relax at Free Public Beaches & Parks Cooler Months",
                "summary": "Reset head cleanly without paying Dubai luxury brunch money.",
            },
            "C": {
                "label": "Chase High-Spend Marina Nightlife Every Weekend",
                "summary": "Kill boredom small time while draining AED reserve fast.",
            },
        },
    },
    "ae_dxb_13_zero_personal_income_tax_advantage": {
        "title": "0% UAE Personal Income Tax Help You Stack Emergency Buffer Fast",
        "description": "With zero personal income tax on Dubai salary, your take-home percentage higher well than Europe or North America - great window to lock savings.",
        "choices": {
            "A": {
                "label": "Lock Next 2 Rent Cheques + 3-Month Safety Reserve",
                "summary": "Clear Dubai post-dated cheque stress forever.",
            },
            "B": {
                "label": "Stay in Modest Flat & Invest Monthly Surplus",
                "summary": "Convert 0% tax advantage into real wealth cushion.",
            },
            "C": {
                "label": "Move Sharp-Sharp Into Downtown Luxury Tower",
                "summary": "Spend the entire tax advantage inside heavy rent and DEWA.",
            },
        },
    },
    "ae_dxb_14_employer_housing_or_flight_allowance": {
        "title": "Probation Complete Unlock Annual Lagos Flight & Salary Review",
        "description": "Passing 6-month UAE probation unlock contract perks like yearly return ticket back to Lagos or performance salary boost.",
        "choices": {
            "A": {
                "label": "Save Allowance Toward Rent Cheque & Emergency Cash",
                "summary": "Turn work perk into solid financial breathing room.",
            },
            "B": {
                "label": "Use Flight Ticket Go Refresh With Family in Lagos",
                "summary": "See loved ones back home without touching rent buffer.",
            },
            "C": {
                "label": "Negotiate Higher Monthly Housing Stipend",
                "summary": "Cushion upcoming Ejari renewal rent jump.",
            },
        },
    },
    "ae_dxb_15_dewa_deposit_refund_or_scholarship": {
        "title": "Dubai Merit Scholarship or Paid Internet City / DIFC Internship",
        "description": "Strong first-semester university grades earn tuition merit discount or paid Free-Zone internship inside Dubai Internet City / DIFC.",
        "choices": {
            "A": {
                "label": "Put Merit Discount Straight Against Tuition Fee",
                "summary": "Cut NGN-to-AED school fee conversion stress.",
            },
            "B": {
                "label": "Take Paid Free-Zone Internship With School NOC",
                "summary": "Earn clean monthly AED income legally.",
            },
            "C": {
                "label": "Network Hard for Post-Graduation Sponsorship Role",
                "summary": "Convert internship directly into full-time UAE job visa.",
            },
        },
    },

    # =========================================================================
    # DUBLIN, IRELAND (ie_dub_01 .. ie_dub_15)
    # =========================================================================
    "ie_dub_01_irp_burgh_quay_registration": {
        "title": "Burgh Quay IRP Registration Queue & Mandatory €300 Fee",
        "description": "As non-EEA resident staying over 90 days inside Dublin, you must book first-time Irish Residence Permit (IRP) at Burgh Quay and pay €300 fee.",
        "choices": {
            "A": {
                "label": "Book Burgh Quay Appointment Now & Pay €300",
                "summary": "Collect Stamp 1/1G/2 IRP card cleanly inside 90-day rule.",
            },
            "B": {
                "label": "Arrange Full Proof Pack Before Entering Office",
                "summary": "Carry passport, insurance, and employer/college letters make dem no bounce you.",
            },
            "C": {
                "label": "Postpone Booking Until Month 3",
                "summary": "Risk heavy Burgh Quay queue backlog and work/travel delay.",
            },
        },
    },
    "ie_dub_02_revenue_emergency_tax": {
        "title": "40% Irish Emergency Tax Hit Before PPSN & Revenue myAccount",
        "description": "You start Dublin job before PPSN come out or before linking your job inside Revenue myAccount - triggering heavy 40% Irish Emergency Tax on first pay.",
        "choices": {
            "A": {
                "label": "Apply on MyWelfare.ie & Register Job on Revenue",
                "summary": "Send RPN tax update quick so next payroll refund overpaid Euro.",
            },
            "B": {
                "label": "Use Arrival Cash Cover Month-1 Rent",
                "summary": "Stay calm while waiting for next payroll tax refund.",
            },
            "C": {
                "label": "Wait Months Before Opening Revenue myAccount",
                "summary": "Suffer repeated 40% emergency tax deductions unnecessarily.",
            },
        },
    },
    "ie_dub_03_dublin_housing_shortage_and_scam_risk": {
        "title": "Tight Dublin House Hunting & Fake Deposit Transfer Scam Alert",
        "description": "Serious housing shortage for Dublin put 20+ people inside one room viewing and bring plenty fake online listings wey dey ask wire transfer unseen.",
        "choices": {
            "A": {
                "label": "Extend Short Stay & Inspect Every House In Person",
                "summary": "Never send deposit before viewing; confirm RTB registration first.",
            },
            "B": {
                "label": "Check Dublin Commuter Rail & Bus Towns",
                "summary": "Accept longer TFI Leap commute for realistic rent and room availability.",
            },
            "C": {
                "label": "Wire Deposit Sharp-Sharp Without Viewing Room",
                "summary": "High chance to lose whole move-in savings to fake landlord.",
            },
        },
    },
    "ie_dub_04_paye_prsi_usc_gross_to_net": {
        "title": "Triple Irish Payslip Deductions: PAYE, PRSI & USC",
        "description": "Your first full Irish salary slip deduct PAYE Income Tax, PRSI social insurance, and Universal Social Charge (USC) - dropping net pay lower than expected.",
        "choices": {
            "A": {
                "label": "Reset Monthly Budget Strictly on Net Take-Home Pay",
                "summary": "Match rent and Naija support to actual cash after PAYE/PRSI/USC.",
            },
            "B": {
                "label": "Claim Every Revenue Tax Credit Online",
                "summary": "Confirm Personal, Employee, and Irish Rent Tax Credit active.",
            },
            "C": {
                "label": "Keep Spending Based on Gross Offer Figure",
                "summary": "Run into monthly cash deficit again and again.",
            },
        },
    },
    "ie_dub_05_gp_out_of_pocket_and_private_insurance": {
        "title": "Pay-Per-Visit Dublin GP Fee When You No Get Medical Card",
        "description": "Unlike UK NHS free GP, most workers and students in Ireland pay out-of-pocket per doctor visit unless you carry GP Visit Card or private cover.",
        "choices": {
            "A": {
                "label": "Use Campus Student Clinic or Employer Health Plan",
                "summary": "Get subsidized GP fee or insurer cash back.",
            },
            "B": {
                "label": "Pay Private GP & Keep Receipt for Med 1 Tax Relief",
                "summary": "Reclaim 20% Irish medical tax credit through Revenue.",
            },
            "C": {
                "label": "Avoid Doctor Even When Sickness Strong",
                "summary": "Risk illness getting worse and paying higher hospital A&E fee.",
            },
        },
    },
    "ie_dub_06_tfi_leap_90min_and_student_card": {
        "title": "TFI Leap Card 90-Minute Transfer & 50% Student/Youth Discount",
        "description": "Paying cash coin on Dublin Bus cost way more - getting TFI Leap Card (or Student/Young Adult 50% discount card) slash weekly commute bills.",
        "choices": {
            "A": {
                "label": "Apply Student / Youth or Adult TFI Leap Card",
                "summary": "Unlock 90-minute free transfers and weekly fare cap.",
            },
            "B": {
                "label": "Join Employer TaxSaver Commuter Scheme",
                "summary": "Pay monthly transit straight from pre-tax salary.",
            },
            "C": {
                "label": "Keep Dropping Cash Singles on Dublin Bus",
                "summary": "Spend extra every trip and miss transfer fare caps.",
            },
        },
    },
    "ie_dub_07_stamp2_student_work_hours": {
        "title": "Stamp 2 Student 20-Hr Term Limit vs. 40-Hr Summer/Christmas Window",
        "description": "Stamp 2 students in Ireland get 20 hrs/week limit during lecture terms, opening to 40 hrs/week only June–September and 15 Dec–15 Jan.",
        "choices": {
            "A": {
                "label": "Keep 20 Hrs in Term & Work 40 Hrs Only in Holiday",
                "summary": "Protect Stamp 2 renewal and Stamp 1G Graduate eligibility.",
            },
            "B": {
                "label": "Run Lean Budget Across Academic Term Months",
                "summary": "Protect grades and dodge overwork burnout.",
            },
            "C": {
                "label": "Work Cash-in-Hand Pass 20 Hours Inside Term",
                "summary": "Put IRP card renewal and Irish stay in serious trouble.",
            },
        },
    },
    "ie_dub_08_irish_bank_account_setup": {
        "title": "Irish Bank Account & Proof-of-Address Loop on Arrival",
        "description": "Traditional banks (AIB/BOI) ask Dublin address proof and IRP before opening current account, yet employers need Euro IBAN pay salary.",
        "choices": {
            "A": {
                "label": "Open Regulated Irish Digital Bank (Revolut IE IBAN)",
                "summary": "Start receiving Euro salary sharply with valid IE IBAN.",
            },
            "B": {
                "label": "Use Employer / College Letter at High-Street Bank",
                "summary": "Open traditional Irish bank account inside Month 1.",
            },
            "C": {
                "label": "Delay Opening Euro IBAN Account",
                "summary": "Hold up first salary credit and pay FX fees on Nigerian cards.",
            },
        },
    },
    "ie_dub_09_winter_damp_and_electricity_bills": {
        "title": "Heavy Bi-Monthly Winter Power & Gas Bills Inside Dublin Flatshares",
        "description": "Every-two-month Irish electricity and gas bills jump high across damp windy Dublin winters inside older BER-rated flatshares.",
        "choices": {
            "A": {
                "label": "Switch Tariff Supplier & Send Real Meter Readings",
                "summary": "Dodge inflated estimated bills and lock lower kWh rate.",
            },
            "B": {
                "label": "Run Monthly Utility Pot With Your Flatmates",
                "summary": "Spread big two-month winter bill smoothly every month.",
            },
            "C": {
                "label": "Leave Electric Heaters On Without Tracking",
                "summary": "Trigger painful bi-monthly utility arrears.",
            },
        },
    },
    "ie_dub_10_critical_skills_vs_general_permit_hiring": {
        "title": "Stamp 1G & Critical Skills Work Permit Check by Dublin Recruiters",
        "description": "Dublin HR teams check closely whether you get Stamp 1G graduate stay or qualify for Critical Skills Permit, rewarding focused applications.",
        "choices": {
            "A": {
                "label": "Focus on Multinationals, HSE & Tech Sponsors",
                "summary": "Target companies used to sponsoring Critical Skills and Stamp 1G.",
            },
            "B": {
                "label": "Take Legal Interim Retail/Care Role While Interviewing",
                "summary": "Protect EUR cash buffer during long corporate hiring steps.",
            },
            "C": {
                "label": "Send Mass CVs Without Explaining Work Permission",
                "summary": "Collect avoidable recruiter rejections and extend job hunt.",
            },
        },
    },
    "ie_dub_11_diaspora_remittance_dublin_lagos": {
        "title": "Naija Family Support Request Meet Heavy Dublin Rent",
        "description": "Relatives back for Lagos call for urgent Euro assistance during a month when Dublin house rent already chop big share of paycheck.",
        "choices": {
            "A": {
                "label": "Send Capped Amount Strictly Inside Monthly Limit",
                "summary": "Support family cleanly while keeping Dublin rent and IRP safe.",
            },
            "B": {
                "label": "Send Full Requested Money Sharp-Sharp",
                "summary": "Relieve home urgently, putting next month rent at high risk.",
            },
            "C": {
                "label": "Coordinate Group Support With Siblings",
                "summary": "Split home bill fairly across diaspora family.",
            },
        },
    },
    "ie_dub_12_dublin_rain_and_community_belonging": {
        "title": "Nonstop Dublin Rain & Crowded House-Viewing Fatigue",
        "description": "Weeks of Atlantic drizzle and house-viewing queues drain strength - until you find Ireland's welcoming Nigerian diaspora and Moore Street.",
        "choices": {
            "A": {
                "label": "Link Nigerian-Irish Circles & Moore Street Shops",
                "summary": "Get Naija food staples, warm housing leads, and good company.",
            },
            "B": {
                "label": "Clear Head With Coastal DART Walk / Campus Clubs",
                "summary": "Recharge spirit cleanly without straining EUR savings.",
            },
            "C": {
                "label": "Lock Yourself Solo Inside Shared Room",
                "summary": "Allow isolation and mental stress build quietly.",
            },
        },
    },
    "ie_dub_13_revenue_refund_and_rent_tax_credit": {
        "title": "Irish Rent Tax Credit & Emergency Tax Refund via Revenue",
        "description": "Updating Revenue myAccount claim the statutory Irish Rent Tax Credit (for RTB-registered flats) plus refund earlier Emergency Tax cut.",
        "choices": {
            "A": {
                "label": "Claim Irish Rent & Emergency Tax Refund Online",
                "summary": "Collect direct bank transfer refund from Revenue.",
            },
            "B": {
                "label": "Upload GP Receipts for 20% Med 1 Tax Relief Too",
                "summary": "Recover part of cash spent on Dublin doctor visits.",
            },
            "C": {
                "label": "Save Refund Specifically for €300 IRP Renewal",
                "summary": "Remove next-year visa renewal fee headache completely.",
            },
        },
    },
    "ie_dub_14_dublin_multinational_offer": {
        "title": "Dublin Tech / Pharma / Healthcare Offer With Private Medical Cover",
        "description": "You secure permanent Dublin contract with solid Euro pay, employer VHI/Laya private health plan, and pension matching.",
        "choices": {
            "A": {
                "label": "Accept Job & Build 3-Month Dublin Cushion Fast",
                "summary": "Turn Dublin high-rent vulnerability into strong stability.",
            },
            "B": {
                "label": "Join Employer TaxSaver Leap Card Plan",
                "summary": "Save income tax while slashing commute spending.",
            },
            "C": {
                "label": "Rent Solo City-Centre Apartment Immediately",
                "summary": "Enjoy full privacy, though fixed monthly burn go jump sharply.",
            },
        },
    },
    "ie_dub_15_summer_40hr_earnings_boost": {
        "title": "Stamp 2 Summer 40-Hour Window Boosts Student Cash Reserve",
        "description": "June arrive and Irish Stamp 2 rules legally open 40-hour weeks till September, letting you double shifts and rebuild EUR runway.",
        "choices": {
            "A": {
                "label": "Work Full 40 Hours & Save Surplus for Autumn",
                "summary": "Pre-fund next semester rent and winter power bills.",
            },
            "B": {
                "label": "Work 32–35 Hours to Guard Thesis & Rest",
                "summary": "Grow income cleanly without burning out before exams.",
            },
            "C": {
                "label": "Spend Summer Cash on European Trips",
                "summary": "Enjoy summer well, though winter cash buffer go stay thin.",
            },
        },
    },

    # =========================================================================
    # SYDNEY, AUSTRALIA (au_syd_01 .. au_syd_15)
    # =========================================================================
    "au_syd_01_tfn_top_rate_withholding": {
        "title": "No ATO Tax File Number (TFN) Trigger 47% Top Tax Withholding",
        "description": "Starting first Sydney job before giving employer your ATO Tax File Number make dem withhold pay at Australia highest 47% marginal tax rate.",
        "choices": {
            "A": {
                "label": "Apply Free Online via ATO First Week",
                "summary": "Give HR your TFN within 28 days so normal PAYG tax rate apply.",
            },
            "B": {
                "label": "Manage Month-1 With AUD Reserve & Reclaim July",
                "summary": "Wait for post-30 June ATO tax refund to return overpaid deductions.",
            },
            "C": {
                "label": "Postpone TFN Registration for Months",
                "summary": "Lose almost half your gross pay temporarily every fortnight.",
            },
        },
    },
    "au_syd_02_weekly_rent_and_nsw_rbo_bond": {
        "title": "Sydney Weekly Rent Pricing & 4-Week NSW Bond Squeeze",
        "description": "Sydney landlords quote rent PER WEEK instead of monthly - moving in require 4-week bond lodged inside NSW Rental Bonds Online plus 2 weeks advance.",
        "choices": {
            "A": {
                "label": "Lodge Bond Directly on NSW Rental Bonds Online",
                "summary": "Verify weekly-to-monthly math and protect full bond refund.",
            },
            "B": {
                "label": "Start Inside Western Sydney / Parramatta Sharehouse",
                "summary": "Drop weekly rent heavy while staying right on Sydney Trains.",
            },
            "C": {
                "label": "Hand Cash Bond Straight to Unverified Subletter",
                "summary": "Risk losing whole bond without NSW Fair Trading cover.",
            },
        },
    },
    "au_syd_03_no_medicare_oshc_ovhc_gap": {
        "title": "No Nigeria–Australia Medicare Agreement: OSHC/OVHC & Gap Bills",
        "description": "Because Nigeria no get reciprocal health pact with Australia, temporary visa holders no qualify for Medicare and gats keep OSHC/OVHC - plus specialist gap fees.",
        "choices": {
            "A": {
                "label": "Visit Direct-Billing OSHC/OVHC Partner Clinic",
                "summary": "Keep out-of-pocket cash tiny and claim insurer portion cleanly.",
            },
            "B": {
                "label": "Pay Specialist Upfront & Claim Rebate Online",
                "summary": "Get faster appointment while waiting partial insurer payout.",
            },
            "C": {
                "label": "Let OVHC/OSHC Expire to Save Premium",
                "summary": "Break visa condition 8501 and risk massive hospital debt.",
            },
        },
    },
    "au_syd_04_opal_weekly_fare_cap": {
        "title": "Sydney Opal Card Weekly Cap & Off-Peak Train Savings",
        "description": "Moving from Parramatta/Liverpool into CBD on Sydney Trains and Metro stack up unless you lock Opal weekly fare cap and off-peak discounts.",
        "choices": {
            "A": {
                "label": "Use One Same Opal / Card to Trigger Weekly Cap",
                "summary": "Stop paying once you hit NSW statutory weekly cap.",
            },
            "B": {
                "label": "Travel Inside Off-Peak Hours Whenever Possible",
                "summary": "Save 30% on Sydney Trains and Metro fares legally.",
            },
            "C": {
                "label": "Swap Cards Mid-Week or Ride Ubers Often",
                "summary": "Lose weekly Opal cap and push transport spend way up.",
            },
        },
    },
    "au_syd_05_student_48hr_fortnight_cap": {
        "title": "Subclass 500 Student Visa 48-Hour Fortnight Work Cap",
        "description": "During school terms, Australia limit Subclass 500 students strictly to 48 hours every two weeks - requiring tight roster tracking across shifts.",
        "choices": {
            "A": {
                "label": "Track Every Fortnight Strictly Under 48 Hours",
                "summary": "Keep visa 100% safe and chase higher-paying weekend hours.",
            },
            "B": {
                "label": "Work Full-Time During Official Semester Holidays",
                "summary": "Stack AUD legally when university dey on official break.",
            },
            "C": {
                "label": "Take Cash Shifts Above 48 Hrs/Fortnight",
                "summary": "Risk visa cancellation and boss underpaying you.",
            },
        },
    },
    "au_syd_06_fair_work_underpayment_check": {
        "title": "Fair Work Casual Rate & Sunday Penalty Pay Verification",
        "description": "Casual hospitality or warehouse supervisor offer flat 'cash rate' way under Australia legal casual loading and Sunday penalty wages.",
        "choices": {
            "A": {
                "label": "Check Fair Work Calculator & Insist Legal Payroll",
                "summary": "Collect full legal hourly rate, Sunday penalty pay, and Super.",
            },
            "B": {
                "label": "Move to Compliant Corporate / Aged-Care Employer",
                "summary": "Earn genuine Australian penalty rates safely on payroll.",
            },
            "C": {
                "label": "Accept Underpaid Cash Rate Quietly",
                "summary": "Lose plenty rightful wages and retirement Super contributions.",
            },
        },
    },
    "au_syd_07_superannuation_fund_selection": {
        "title": "Superannuation Setup & Stopping Multiple-Account Fee Drain",
        "description": "Australian employers pay Superannuation on top wages - giving different casual jobs new default funds split your money and charge double fees.",
        "choices": {
            "A": {
                "label": "Pick One Low-Fee Industry Super Fund on myGov",
                "summary": "Give same Super fund to every job make account fees stay low.",
            },
            "B": {
                "label": "Start With Default Fund & Merge Later on myGov",
                "summary": "Fast job start with small follow-up cleanup.",
            },
            "C": {
                "label": "Open New Default Account at Every Casual Job",
                "summary": "Allow multiple admin fees chop your retirement balance.",
            },
        },
    },
    "au_syd_08_australian_local_references_hurdle": {
        "title": "Sydney Hiring Ask Local Referees & Australian Skills Check",
        "description": "Landing mid-level office, engineering, or nursing jobs in Sydney stall until you get Australian referees or pass AHPRA/Engineers Australia check.",
        "choices": {
            "A": {
                "label": "Start With Contract/Temp Role Build Local Referees",
                "summary": "Earn steady AUD today while locking Australian job references.",
            },
            "B": {
                "label": "Join Sydney Naija Professionals & Trade Meetups",
                "summary": "Open warm referrals across Sydney CBD and Parramatta.",
            },
            "C": {
                "label": "Keep Sending Cold Applications Without Referees",
                "summary": "Drag out job-hunt months and drain AUD runway.",
            },
        },
    },
    "au_syd_09_sydney_rental_inspection_queue": {
        "title": "Saturday Open-Home Inspection Queues & Extended Short-Stay",
        "description": "Low Sydney vacancy turn Saturday inspections into queues of 20+ renters, stretching hotel/Airbnb spend while waiting lease approval.",
        "choices": {
            "A": {
                "label": "Ready 100-Point ID & Payslip Pack Before Viewing",
                "summary": "Submit digital application straight from inspection to win faster.",
            },
            "B": {
                "label": "Widen Search to Blacktown, Strathfield, or Auburn",
                "summary": "Lower weekly rent and secure flat faster on train line.",
            },
            "C": {
                "label": "Bid Above Listed Weekly Rent to Beat Crowd",
                "summary": "Win unit fast, though higher weekly burn go stay permanent.",
            },
        },
    },
    "au_syd_10_sydney_cost_of_groceries_and_power": {
        "title": "Quarterly Australian Energy Bills & Supermarket Price Pinch",
        "description": "Sydney power and gas bills arrive every 3 months (instead of monthly), hitting hard alongside pricey convenience groceries.",
        "choices": {
            "A": {
                "label": "Compare Tariffs on Energy Made Easy & Shop Aldi",
                "summary": "Cut power plan rate and shop fresh at Paddy's Markets / Aldi.",
            },
            "B": {
                "label": "Keep Monthly Utility Pot for 3-Month Bills",
                "summary": "Set aside light money monthly so quarterly invoice no shock you.",
            },
            "C": {
                "label": "Pay Late Standing-Offer Bills Without Checking",
                "summary": "Absorb expensive default energy rates.",
            },
        },
    },
    "au_syd_11_diaspora_remittance_aud_ngn": {
        "title": "9–11 Hour Time Difference & Urgent Lagos Family Support",
        "description": "Overnight WhatsApp call from home request AUD help right before your fortnightly Sydney rent debit leave account.",
        "choices": {
            "A": {
                "label": "Protect Fortnightly Rent First & Send Budgeted Help",
                "summary": "Keep Sydney roof steady while still helping family back home.",
            },
            "B": {
                "label": "Send Full Requested Money Sharp-Sharp",
                "summary": "Ease home stress fast, though personal AUD cushion go drop.",
            },
            "C": {
                "label": "Split Remittance With Other Relatives",
                "summary": "Share responsibility sustainably across family.",
            },
        },
    },
    "au_syd_12_distance_homesickness_sydney": {
        "title": "24-Hour Flight Distance & Year-1 Sydney Homesickness",
        "description": "Sheer distance and costly flights back to Lagos make missing birthdays and family moments hit hard during Year 1 in Australia.",
        "choices": {
            "A": {
                "label": "Plug Into Nigerian-Australian Circles & Afro Shops",
                "summary": "Build local fellowship, church/community ties, and Naija food access.",
            },
            "B": {
                "label": "Enjoy Free Coastal Walks & Planned Lagos Calls",
                "summary": "Navigate 9–11 hr time difference thoughtfully without extra cost.",
            },
            "C": {
                "label": "Work Yourself Solo Every Weekend Shift",
                "summary": "Add extra AUD, though fatigue and burnout go climb sharp-sharp.",
            },
        },
    },
    "au_syd_13_ato_july_tax_refund": {
        "title": "Post-30 June ATO Tax Refund Drop via myGov",
        "description": "Lodging your Australian tax return via myGov/ATO after June 30 return excess PAYG tax from arrival year or earlier no-TFN deduction.",
        "choices": {
            "A": {
                "label": "Lodge Free on myTax (myGov) & Bank Full Refund",
                "summary": "Reclaim overpaid tax straight without paying agent fee.",
            },
            "B": {
                "label": "Use Registered Tax Agent for Work Deductions",
                "summary": "Claim uniform, tools, and home-office tax deductions cleanly.",
            },
            "C": {
                "label": "Ring-Fence Refund for Next Year OSHC/OVHC Renewal",
                "summary": "Remove big upcoming insurance renewal headache.",
            },
        },
    },
    "au_syd_14_sunday_penalty_or_permanent_role": {
        "title": "Permanent Sydney Contract or High-Rate Sunday Penalty Shifts",
        "description": "Stepping into permanent salaried role - or locking legal Sunday/public-holiday penalty shifts - raise your monthly AUD earnings well.",
        "choices": {
            "A": {
                "label": "Take Permanent Job With Paid Leave Perks",
                "summary": "Gain steady salary plus 4 weeks statutory paid holiday.",
            },
            "B": {
                "label": "Prioritize Legal Sunday Shifts Inside 48-Hr Student Cap",
                "summary": "Maximize pay per hour without breaching student visa rules.",
            },
            "C": {
                "label": "Push Extra Pay Straight Into 3-Month AUD Buffer",
                "summary": "Lock lasting Year-1 financial peace.",
            },
        },
    },
    "au_syd_15_medicare_transition_or_scholarship": {
        "title": "Sydney Merit Scholarship or PR Medicare Transition Savings",
        "description": "Strong grades unlock tuition scholarship - or permanent residency grant open Services Australia Medicare enrolment, removing private OVHC cost.",
        "choices": {
            "A": {
                "label": "Enroll in Medicare or Claim Scholarship Sharp-Sharp",
                "summary": "Capture immediate recurring monthly cash savings.",
            },
            "B": {
                "label": "Route Savings Into Emergency Reserve",
                "summary": "Strengthen 3-month Sydney runway.",
            },
            "C": {
                "label": "Invest Time Inside Career Network",
                "summary": "Accelerate senior Australian job growth.",
            },
        },
    },

    # =========================================================================
    # KIGALI, RWANDA (rw_kgl_01 .. rw_kgl_15)
    # =========================================================================
    "rw_kgl_01_irembo_residence_permit_setup": {
        "title": "IremboGov Residence Permit Application & Police Clearance Check",
        "description": "Moving from arrival visa into Rwandan student, work, or residence permit require submitting notarized papers and police clearance on IremboGov.",
        "choices": {
            "A": {
                "label": "Upload Full Document Pack on IremboGov Early",
                "summary": "Collect permit cleanly via official billing code with zero middleman.",
            },
            "B": {
                "label": "Pay Verified Notary & Translation Support",
                "summary": "Sort paperwork formatting sharply so application no get bounced.",
            },
            "C": {
                "label": "Allow Initial 30-Day Entry Window Expire",
                "summary": "Risk daily overstay fines from Immigration Directorate.",
            },
        },
    },
    "rw_kgl_02_nida_foreigner_id": {
        "title": "NIDA Foreigner ID Unlocks Local Kigali Banking & Full MoMo Limits",
        "description": "After Rwandan residence permit clear, NIDA Foreigner ID biometrics open higher Mobile Money (MoMo) tiers, local bank accounts, and smooth utility setup.",
        "choices": {
            "A": {
                "label": "Complete NIDA Biometrics Right After Permit Approval",
                "summary": "Open Kigali bank account and full cashless MoMo access.",
            },
            "B": {
                "label": "Manage Passport-Linked Temporary MoMo Meanwhile",
                "summary": "Pay daily rides and market smoothly while ID card dey print.",
            },
            "C": {
                "label": "Use Foreign Nigerian Card Withdrawals Only",
                "summary": "Lose money on cross-border FX spreads every single week.",
            },
        },
    },
    "rw_kgl_03_rra_paye_and_rssb_deductions": {
        "title": "RRA PAYE & RSSB Statutory Cuts on First Kigali Salary Slip",
        "description": "Your first formal Kigali payslip deduct RRA Pay As You Earn (PAYE) income tax plus RSSB pension, maternity, and medical funds in whole Francs.",
        "choices": {
            "A": {
                "label": "Confirm Net vs. Gross Terms With HR",
                "summary": "Match monthly rent and Naija transfer to real net RWF salary.",
            },
            "B": {
                "label": "Verify Employer Remit RSSB on Ishema Portal",
                "summary": "Protect your pension savings and Rwandan social cover.",
            },
            "C": {
                "label": "Plan Monthly Spending From Gross Offer Only",
                "summary": "Fall into recurring cash shortfalls every month.",
            },
        },
    },
    "rw_kgl_04_mutuelle_vs_private_health_insurance": {
        "title": "Kigali Health Cover: Mutuelle (CBHI) vs. RAMA / Private HMO",
        "description": "Rwanda Mutuelle de Santé (CBHI) serve qualifying resident households, while expat workers and foreign students normally carry RSSB RAMA or private medical cover.",
        "choices": {
            "A": {
                "label": "Enroll Inside Employer RAMA or Local Private HMO",
                "summary": "Access King Faisal and Legacy clinics smoothly without surprise cash bill.",
            },
            "B": {
                "label": "Verify University Campus Student Medical Cover",
                "summary": "Check school health policy before paying duplicate insurance.",
            },
            "C": {
                "label": "Move Around Cash-Only Without Health Insurance",
                "summary": "Save monthly premium today, but risk heavy emergency hospital bill.",
            },
        },
    },
    "rw_kgl_05_kigali_expat_vs_local_rent_pricing": {
        "title": "USD-Quoted Expat Villas vs. RWF Local Apartments in Kigali",
        "description": "Furnished flats inside Kimihurura or Nyarutarama often charge steep USD expat rates, whereas RWF flats inside Remera, Kicukiro, or Kimironko slash burn.",
        "choices": {
            "A": {
                "label": "Rent RWF-Priced Flat in Remera, Kimironko, or Kicukiro",
                "summary": "Keep housing aligned with local RWF salary and avoid dollar rent.",
            },
            "B": {
                "label": "Share Furnished House With Tech/Grad Peers",
                "summary": "Split rent, fibre internet, and security guard evenly.",
            },
            "C": {
                "label": "Sign USD-Quoted Luxury Expat Apartment",
                "summary": "Carry heavy monthly burn wey jump anytime dollar rise.",
            },
        },
    },
    "rw_kgl_06_tap_and_go_and_moto_commute": {
        "title": "Kigali Tap&Go Cashless Bus vs. Daily Moto-Taxi Budget",
        "description": "Kigali clean public buses use Tap&Go smart card at very cheap RWF fares, while riding metered moto-taxis or Yego cabs everywhere multiply spend.",
        "choices": {
            "A": {
                "label": "Load Tap&Go Smart Card for Daily Bus",
                "summary": "Keep monthly Kigali transport lean and steady.",
            },
            "B": {
                "label": "Mix Tap&Go Bus With Metered Moto When Rain Fall",
                "summary": "Balance fast movement during rain with strict budget.",
            },
            "C": {
                "label": "Ride Private Cabs & Motos Every Trip",
                "summary": "Push monthly RWF transport spending way above plan.",
            },
        },
    },
    "rw_kgl_07_prepaid_cashpower_and_fibre_setup": {
        "title": "REG Prepaid CashPower Light & Home Fibre Setup",
        "description": "Kigali apartments run prepaid REG CashPower tokens via MoMo plus fast fibre/4G internet - requiring router setup and watching electric water heater usage.",
        "choices": {
            "A": {
                "label": "Watch CashPower Tier & Share Fibre Cost",
                "summary": "Keep power tokens and remote-work internet very affordable.",
            },
            "B": {
                "label": "Install Dedicated High-Speed Fibre for Remote Calls",
                "summary": "Pay small extra monthly for rock-solid client video meetings.",
            },
            "C": {
                "label": "Leave Electric Water Heater On 24/7",
                "summary": "Jump CashPower meter into pricier RWF tariff bands fast.",
            },
        },
    },
    "rw_kgl_08_imported_groceries_vs_kimironko_market": {
        "title": "Pricey Imported Supermarkets vs. Kimironko Fresh Produce Market",
        "description": "Buying imported brands inside upscale Kigali supermarkets double your grocery bill compared to fresh food shopping at Kimironko or Nyabugogo markets.",
        "choices": {
            "A": {
                "label": "Buy Fresh Weekly Staples at Kimironko Market",
                "summary": "Slash monthly food spend heavily with fresh local harvest.",
            },
            "B": {
                "label": "Combine Local Markets With Selective Supermarket Items",
                "summary": "Keep balanced variety while controlling monthly food bill.",
            },
            "C": {
                "label": "Buy Imported Brands & Eat Out Daily Kimihurura",
                "summary": "Drain RWF runway much faster than expected.",
            },
        },
    },
    "rw_kgl_09_small_local_job_market_competition": {
        "title": "Compact Kigali Job Market & Regional/Remote Role Strategy",
        "description": "Kigali domestic corporate space smaller than Lagos or London, so job seekers dey combine local hub networking with remote or pan-African roles.",
        "choices": {
            "A": {
                "label": "Network at Norrsken & Kigali Innovation City",
                "summary": "Meet NGOs, fintech teams, and pan-African startups hiring locally.",
            },
            "B": {
                "label": "Mix Local Consulting With Remote Foreign Clients",
                "summary": "Bring extra FX/RWF cleanly while respecting RRA tax rules.",
            },
            "C": {
                "label": "Wait Quietly for Local Job Portal Replies",
                "summary": "Stretch out job search and burn through RWF reserve.",
            },
        },
    },
    "rw_kgl_10_student_work_permit_and_tuition_fx": {
        "title": "USD-Quoted University Tuition Exposure & Campus Fellowship Rules",
        "description": "International universities inside Kigali (e.g. CMU-Africa, ALU) quote fees or stipends in USD while rent pay in RWF, calling for smart FX timing.",
        "choices": {
            "A": {
                "label": "Apply Campus Research or Teaching Fellowship",
                "summary": "Cover monthly living expenses legally inside campus ecosystem.",
            },
            "B": {
                "label": "Plan Tuition FX Early Through BNR-Licensed Banks",
                "summary": "Dodge last-minute panic exchange spreads.",
            },
            "C": {
                "label": "Wait Till Registration Deadline Convert Naira",
                "summary": "Absorb unfavourable rush FX rates.",
            },
        },
    },
    "rw_kgl_11_diaspora_remittance_kigali_lagos": {
        "title": "Sending Money Back to Lagos & Intra-Africa FX Transfer Charges",
        "description": "Wiring support from Kigali back home involve cross-border transfer fees and RWF/NGN exchange spreads wey you must budget carefully around rent.",
        "choices": {
            "A": {
                "label": "Compare Licensed Fintechs & Set Monthly Remittance Cap",
                "summary": "Lower transfer fees while keeping Kigali rent money untouched.",
            },
            "B": {
                "label": "Send Full Requested Cash via Bank Wire",
                "summary": "Sort family urgently, though bank wire fee go bite.",
            },
            "C": {
                "label": "Explain Early Relocation Runway Back Home",
                "summary": "Pause transfers until steady Kigali income settle.",
            },
        },
    },
    "rw_kgl_12_umuganda_and_cultural_adaptation": {
        "title": "Last-Saturday Umuganda Day & Adjusting to Quiet Kigali Rhythm",
        "description": "Every last Saturday morning (Umuganda), shops and buses pause for community sanitation - big pace shift from Lagos hustle plus everyday Kinyarwanda.",
        "choices": {
            "A": {
                "label": "Join Local Umuganda & Learn Everyday Kinyarwanda",
                "summary": "Build real neighbourhood trust and smooth daily living.",
            },
            "B": {
                "label": "Shop Friday Evening & Link Naija Expat Community",
                "summary": "Avoid Saturday morning rush while enjoying good diaspora peers.",
            },
            "C": {
                "label": "Stay Grumbling Comparing Kigali to Lagos",
                "summary": "Feed homesickness and slow down emotional settling.",
            },
        },
    },
    "rw_kgl_13_pan_african_hub_role_offer": {
        "title": "Pan-African Tech / NGO / Finance Regional Role Offer in Kigali",
        "description": "Networking inside Kigali hubs and regional institutions land you salaried role with employer medical cover and strong RWF/USD compensation.",
        "choices": {
            "A": {
                "label": "Take Role & Keep Modest RWF Housing",
                "summary": "Stack 6-month emergency cushion sharp-sharp.",
            },
            "B": {
                "label": "Confirm Employer Handle DGIE Permit & RSSB",
                "summary": "Remove visa renewal stress and statutory paperwork cost.",
            },
            "C": {
                "label": "Upgrade Sharp-Sharp to USD Expat Villa",
                "summary": "Spend away big part of salary rise inside luxury dollar rent.",
            },
        },
    },
    "rw_kgl_14_low_overhead_business_or_freelance_registration": {
        "title": "Digital Consulting / Freelance Registration & Regional Billing",
        "description": "Rwanda smooth digital business registration let skilled newcomers with right permit bill pan-African consulting work cleanly.",
        "choices": {
            "A": {
                "label": "Verify Permit Status & Declare Income Cleanly on RRA",
                "summary": "Earn extra legal income with zero tax penalty headache.",
            },
            "B": {
                "label": "Lock Project Money Inside Emergency Buffer",
                "summary": "Protect against surprise permit or travel bills.",
            },
            "C": {
                "label": "Reinvest Part Into Coworking & Client Networking",
                "summary": "Grow steady regional consulting pipeline.",
            },
        },
    },
    "rw_kgl_15_kigali_fellowship_or_tuition_grant": {
        "title": "African Graduate Fellowship or Research Stipend Awarded in Kigali",
        "description": "Strong grades inside Kigali university unlock Mastercard Foundation / departmental research stipend or housing grant.",
        "choices": {
            "A": {
                "label": "Save Monthly Stipend Balance in RWF Reserve",
                "summary": "Finish Year 1 with solid post-graduation safety net.",
            },
            "B": {
                "label": "Fund Industry Certifications & Regional Summits",
                "summary": "Boost career edge across East and West Africa.",
            },
            "C": {
                "label": "Keep Modest Living & Help Home Reasonably",
                "summary": "Balance appreciation with disciplined cash buffer.",
            },
        },
    },
}

from data.scenario_pidgin_pathway import PATHWAY_EXCLUSIVE_PIDGIN
from data.scenario_pidgin_global import GLOBAL_EXPANSION_PIDGIN
from data.scenarios.world_expansion import WORLD_EXPANSION_PIDGIN

SCENARIO_PIDGIN.update(PATHWAY_EXCLUSIVE_PIDGIN)
SCENARIO_PIDGIN.update(GLOBAL_EXPANSION_PIDGIN)
SCENARIO_PIDGIN.update(WORLD_EXPANSION_PIDGIN)
