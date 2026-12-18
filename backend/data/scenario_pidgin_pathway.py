"""
Natural Nigerian Pidgin translations for the 48 pathway-exclusive country scenarios
(2 student, 2 job_hunter, 2 relocating_with_job per destination across all 8 hubs).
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


PATHWAY_EXCLUSIVE_PIDGIN: Dict[str, ScenarioPidgin] = {
    # =========================================================================
    # MANCHESTER, UK
    # =========================================================================
    "uk_man_16_tuition_instalment_fx_squeeze": {
        "title": "UK School Fees Instalment Jam Naira/Pound FX Spread Jump",
        "description": "Your Manchester university second-semester tuition instalment don due as Naira-to-Pound rate spread widen - if you miss am, school fit lock library and portal.",
        "choices": {
            "A": {"label": "Pay Tuition Sharp-Sharp via Approved Portal", "summary": "Clear school hold cleanly even though pound balance go drop."},
            "B": {"label": "Ask University Finance Office for Extra Split", "summary": "Spread payment across extra weeks with small admin follow-up."},
            "C": {"label": "Delay Payment Hoping Say Naira Go Rise", "summary": "Risk late penalty fee and school portal suspension."},
        },
    },
    "uk_man_17_dissertation_vs_night_shifts": {
        "title": "Manchester Dissertation Deadline Jam Weekend Care Shifts",
        "description": "Your MSc dissertation submission land same fortnight agency offer sweet weekend shifts inside your 20-hour Student visa cap.",
        "choices": {
            "A": {"label": "Pause Shifts One Week Finish Strong Dissertation", "summary": "Protect grades and your future Graduate Route visa."},
            "B": {"label": "Run Half Shifts & Type Research Late Night", "summary": "Collect small cash while managing tight sleep."},
            "C": {"label": "Work Full 20-Hr Night Shifts & Rush Paper", "summary": "Collect full pound pay with heavy academic burnout risk."},
        },
    },
    "uk_man_18_cos_sponsorship_salary_wall": {
        "title": "UK Skilled Worker CoS Minimum Salary Threshold Block",
        "description": "Two solid Manchester interviews pause once HR confirm say salary no reach UK Skilled Worker visa sponsorship threshold, forcing sharper focus.",
        "choices": {
            "A": {"label": "Filter Strictly Inside UK Licensed Sponsor List", "summary": "Target NHS Trusts, Manchester tech firms, and verified CoS companies."},
            "B": {"label": "Pay UK Certification to Climb Salary Band", "summary": "Invest upfront pounds to qualify for higher sponsored roles."},
            "C": {"label": "Keep Sending CVs to Small Unlicensed Firms", "summary": "Waste weeks of job-hunt strength and cash runway."},
        },
    },
    "uk_man_19_zero_hour_agency_shift_cut": {
        "title": "Greater Manchester Zero-Hours Agency Cut Your Weekly Shifts",
        "description": "After quiet week around Trafford Park, your temp agency cancel three zero-hour shifts sharply without notice, creating sudden cash gap.",
        "choices": {
            "A": {"label": "Register Two Backup Manchester Agencies Sharp-Sharp", "summary": "Spread shift chances across warehouse, events, and care."},
            "B": {"label": "Use Pound Buffer & Focus on Full-Time Interviews", "summary": "Let savings hold rent while pushing main job search."},
            "C": {"label": "Sit Down Wait for Old Agency to Call Back", "summary": "Lose extra week pay while fixed rent still dey count."},
        },
    },
    "uk_man_20_uk_workplace_pension_auto_enrol": {
        "title": "UK Workplace Pension Auto-Enrol Cut 5% From Month-3 Payslip",
        "description": "At Month 3, your Manchester company auto-enrol you for UK workplace pension (5% your pay + 3% free company match), trimming monthly take-home small.",
        "choices": {
            "A": {"label": "Stay Inside Pension & Collect Free 3% Employer Match", "summary": "Keep tax-free long-term savings growing steady."},
            "B": {"label": "Trim Small Flex Spending Cover the 5% Dip", "summary": "Balance budget smoothly without throwing away company match."},
            "C": {"label": "Opt Out Small Time to Hold Full Monthly Cash", "summary": "Protect short-term pounds, though you miss free 3% match."},
        },
    },
    "uk_man_21_skilled_worker_probation_lockin": {
        "title": "6-Month UK Sponsored Probation & 60-Day Curtailment Pressure",
        "description": "Your Manchester team enter tight sprint just before 6-month probation review - and you know Skilled Worker job loss trigger 60-day UKVI clock.",
        "choices": {
            "A": {"label": "Lock Clear Check-Ins With Manager & Document Work", "summary": "Pass probation cleanly without destroying your health."},
            "B": {"label": "Invest Small Cash in UK Domain Coaching", "summary": "Sharpen delivery fast for strong review and pay rise."},
            "C": {"label": "Grind 60-Hour Weeks Quietly Without Asking Help", "summary": "Deliver sprint while pushing stress and fatigue way up."},
        },
    },

    # =========================================================================
    # TORONTO, CANADA
    # =========================================================================
    "ca_tor_16_international_tuition_fx_due": {
        "title": "Ontario College International Tuition Due & Wire FX Bite",
        "description": "Next semester international tuition drop at your Toronto school, and bank/Flywire CAD transfer fees chop hard into Naira reserve.",
        "choices": {
            "A": {"label": "Clear Tuition Before Registrar Late Fee Drop", "summary": "Keep course registration active and study permit safe."},
            "B": {"label": "Apply Official Financial Aid Instalment Split", "summary": "Spread tuition payment across semester cleanly."},
            "C": {"label": "Miss Deadline & Collect Registrar Late Charge", "summary": "Add avoidable CAD penalty and registration hold stress."},
        },
    },
    "ca_tor_17_pgwp_fulltime_status_risk": {
        "title": "Full-Time Study Load Rule Guard Your Future PGWP",
        "description": "Inside tough Toronto winter term, mind dey tell you drop one course work more shifts - but dropping part-time fit scatter your PGWP eligibility.",
        "choices": {
            "A": {"label": "Keep Full-Time Load & Use Free Campus Tutoring", "summary": "Guard Post-Graduation Work Permit eligibility 100%."},
            "B": {"label": "Trim Shifts 3 Weeks & Tighten Flex Spending", "summary": "Pass every required course without touching legal status."},
            "C": {"label": "Push Heavy Shifts & Rush Coursework", "summary": "Spike burnout and risk failing core classes."},
        },
    },
    "ca_tor_18_gta_survival_gig_winter_slump": {
        "title": "Post-Holiday GTA Warehouse & Delivery Shift Slump",
        "description": "After holiday rush in Toronto, temp warehouse and courier shifts drop across GTA while monthly rent and TTC fares no budge.",
        "choices": {
            "A": {"label": "Switch Fast to Hospital & Logistics Temp Agencies", "summary": "Keep steady survival hours across North York and Mississauga."},
            "B": {"label": "Bridge From CAD Buffer & Push Salaried Interviews", "summary": "Use runway wisely to land permanent corporate role."},
            "C": {"label": "Stay Only on Slow Delivery Apps Inside Snow", "summary": "Drain body strength for tiny net CAD return."},
        },
    },
    "ca_tor_19_express_entry_crs_ielts_retake": {
        "title": "High Express Entry CRS Cut-Off Push CELPIP/IELTS or French Prep",
        "description": "Recent IRCC Express Entry draws stay high - making you weigh paying CAD for CELPIP/IELTS retake or structured French TEF lessons.",
        "choices": {
            "A": {"label": "Pay CELPIP/IELTS Retake After Solid Self-Prep", "summary": "Push CRS score higher with reasonable exam cost."},
            "B": {"label": "Use Free Toronto Public Library French & Job Labs", "summary": "Save cash today while building long-term PR points."},
            "C": {"label": "Ignore Permit Clock While Still Hunting Job", "summary": "Allow heavy immigration stress pile up later."},
        },
    },
    "ca_tor_20_cpp_ei_payroll_deduction_surprise": {
        "title": "CPP & EI Statutory Cuts Shrink Bi-Weekly Toronto Paycheck",
        "description": "Your salaried Toronto payslip deduct Canada Pension Plan (CPP) and Employment Insurance (EI) plus tax - making net pay feel tighter early in the year.",
        "choices": {
            "A": {"label": "Budget Strictly on 2 Net Paychecks Per Month", "summary": "Stay calm and bank the 2 bonus bi-weekly paychecks each year."},
            "B": {"label": "Check TD1 / TD1ON Tax Credit Forms With HR", "summary": "Confirm federal and Ontario tax credits active properly."},
            "C": {"label": "Spend Like Gross Annual Salary Na Net Cash", "summary": "Run avoidable monthly credit-card pressure."},
        },
    },
    "ca_tor_21_toronto_corporate_probation_sprint": {
        "title": "90-Day Ontario Probation & Bay Street Hybrid Sprint",
        "description": "First 90 days at downtown Toronto firm bring tight onboarding targets and hybrid Bay Street commute under Ontario probation rules.",
        "choices": {
            "A": {"label": "Do Bi-Weekly Manager Sync & Deliver Steady", "summary": "Pass 90-day probation cleanly with strong office reputation."},
            "B": {"label": "Buy Sharp Winter Office Coat & Boots Once", "summary": "Spend modest CAD once to handle Bay Street commute comfortably."},
            "C": {"label": "Burn Late Nights Solo Without Asking Clarity", "summary": "Clear probation while pushing early burnout high."},
        },
    },

    # =========================================================================
    # BERLIN, GERMANY
    # =========================================================================
    "de_ber_16_semesterbeitrag_re_enrolment": {
        "title": "Berlin University Semesterbeitrag (Re-Enrolment) Payment Due",
        "description": "Even though Berlin public university no charge tuition, compulsory Semesterbeitrag (union + Semesterticket fee) due - missing am mean exmatriculation.",
        "choices": {
            "A": {"label": "Send Semesterbeitrag Sharp-Sharp via SEPA", "summary": "Lock next term registration and nationwide student transit pass."},
            "B": {"label": "Ask University Social Office for Short Extension", "summary": "Get extra weeks with student hardship paperwork."},
            "C": {"label": "Miss Re-Enrolment Window & Pay Late Fine", "summary": "Risk student-status block and extra admin surcharge."},
        },
    },
    "de_ber_17_german_exam_period_vs_werkstudent": {
        "title": "German Prüfungsphase Exam Block vs. Werkstudent Shift Hours",
        "description": "Heavy written exams (Klausuren) hit your Berlin school, forcing you trim Werkstudent hours so ECTS credits stay healthy for LEA permit renewal.",
        "choices": {
            "A": {"label": "Request Lighter Exam-Week Werkstudent Schedule", "summary": "Guard exam pass rate and stay clean on German study rules."},
            "B": {"label": "Join Campus Study Group & Keep Half Shifts", "summary": "Balance grades and steady small Euro pay."},
            "C": {"label": "Push Full 20 Hours Straight Through Exam Week", "summary": "Risk failing core Klausuren and stretching degree."},
        },
    },
    "de_ber_18_chancenkarte_jobseeker_clock": {
        "title": "Chancenkarte / Job-Seeker Clock & Anabin Degree Check",
        "description": "Berlin job-seeker months dey run while German HR ask formal ZAB / Anabin recognition of your Naija university degree before signing contract.",
        "choices": {
            "A": {"label": "Print Free Anabin Match or Pay €208 ZAB Check Now", "summary": "Clear German HR degree barrier sharp-sharp."},
            "B": {"label": "Target English Berlin Startups Accepting Portfolios", "summary": "Keep zero-fee job momentum while ZAB dey process."},
            "C": {"label": "Wait Till Final Offer Before Checking Anabin", "summary": "Risk losing offer waiting weeks for ZAB certificate."},
        },
    },
    "de_ber_19_minijob_538_cap_juggle": {
        "title": "Managing Berlin Minijob Pay + Voluntary GKV Health Insurance",
        "description": "While hunting full-time Berlin job, Minijob pay cover food and BVG - but paying voluntary GKV health insurance yourself keep cash margin very tight.",
        "choices": {
            "A": {"label": "Move to Midi-Job Role With Employer Health Split", "summary": "Unlock company-shared GKV health cover while interviewing."},
            "B": {"label": "Keep Lean WG Spending & Bridge From Arrival Cash", "summary": "Protect full-time interview focus cleanly."},
            "C": {"label": "Ignore Monthly GKV SEPA Notice", "summary": "Pile up health-insurance arrears and reminder charges."},
        },
    },
    "de_ber_20_blue_card_employer_change_lea": {
        "title": "Year-1 EU Blue Card Job Switch Notice to Berlin LEA",
        "description": "Another Berlin tech firm offer better salary in Month 8 - changing company inside first 12 months on EU Blue Card require formal LEA Ausländerbehörde notice.",
        "choices": {
            "A": {"label": "File LEA Notice Cleanly & Ask Current Firm Match", "summary": "Secure stronger monthly Euro pay with zero permit drama."},
            "B": {"label": "Take New Offer & Submit LEA Change Online", "summary": "Jump salary smoothly while waiting 30-day LEA review."},
            "C": {"label": "Stay Quiet Without Using Your Market Value", "summary": "Zero admin stress, though you leave extra salary behind."},
        },
    },
    "de_ber_21_german_probezeit_relocation_tax": {
        "title": "6-Month German Probezeit & Keeping Umzugskosten Tax Receipts",
        "description": "Your Berlin job carry 6-month Probezeit (2-week notice rule), and saving flight, deposit, and work-setup receipts unlock solid German tax refund.",
        "choices": {
            "A": {"label": "Save Every Arrival Receipt & Lock 90-Day Goals", "summary": "Pass Probezeit cleanly and boost next year Finanzamt refund."},
            "B": {"label": "Get Legal Protection Insurance (Rechtsschutz)", "summary": "Pay small amount for solid workplace and tenant backing."},
            "C": {"label": "Throw Receipts Away & Wing Probation Check-Ins", "summary": "Lose legal tax deductions and carry extra probation worry."},
        },
    },

    # =========================================================================
    # HOUSTON, USA
    # =========================================================================
    "us_hou_16_f1_sevis_full_course_load": {
        "title": "F-1 SEVIS Full-Time Credit Mandate & Bursar Tuition Bill",
        "description": "Houston university bursar drop next term international tuition and student health bill - staying full-time mandatory to protect F-1 SEVIS status.",
        "choices": {
            "A": {"label": "Join University 4-Part Tuition Payment Plan", "summary": "Keep SEVIS active cleanly while easing single-month USD hit."},
            "B": {"label": "Pay Full Semester Balance Once", "summary": "Avoid instalment fees with heavier upfront cash bite."},
            "C": {"label": "Miss Bursar Drop Date", "summary": "Risk class deregistration and urgent DSO SEVIS panic."},
        },
    },
    "us_hou_17_campus_20hr_cap_break_planning": {
        "title": "F-1 Strict 20-Hr Campus Cap vs. Illegal Off-Campus Cash Offer",
        "description": "During Houston semester, F-1 visa strictly allow 20 hrs/week on campus - one acquaintance offer off-campus cash shift wey fit cancel your US visa.",
        "choices": {
            "A": {"label": "Reject Off-Campus Cash & Chase Higher-Pay Campus Lab", "summary": "Keep F-1 record spotless for future CPT, OPT, and H-1B."},
            "B": {"label": "Meet DSO Early to Plan Legal CPT Next Term", "summary": "Line up authorized paid industry internship cleanly."},
            "C": {"label": "Tighten Groceries & Live Strictly Inside Campus Pay", "summary": "Guard USD reserve safely with zero immigration risk."},
        },
    },
    "us_hou_18_opt_90day_unemployment_countdown": {
        "title": "USCIS OPT 90-Day Unemployment Clock Dey Count Up",
        "description": "Your post-completion OPT unemployment days keep climbing as Houston interviews stretch across rounds - passing 90 days end OPT legal status.",
        "choices": {
            "A": {"label": "Take Legal Field Contract / Research Role Sharp-Sharp", "summary": "Pause the 90-day OPT clock cleanly while closing salaried offers."},
            "B": {"label": "Pay Houston Career Coach for Mock Interviews", "summary": "Spend modest USD to convert final rounds faster."},
            "C": {"label": "Wait Strictly for Dream Fortune-500 Email", "summary": "Let 90-day OPT clock climb dangerously near redline."},
        },
    },
    "us_hou_19_us_credential_evaluation_fees": {
        "title": "WES Degree Evaluation & Texas Licensing Board Fees",
        "description": "Houston hospitals, engineering firms, and finance teams ask for NACES/WES course-by-course evaluation or Texas board exam fees before moving forward.",
        "choices": {
            "A": {"label": "Pay WES Evaluation & Target Licensed Houston Sponsors", "summary": "Open regulated salaried roles in Med Center & Energy Corridor."},
            "B": {"label": "Target Non-Licensed Tech/Ops Roles First", "summary": "Earn USD first before funding full board licensing."},
            "C": {"label": "Postpone Credential Check While Rent Dey Run", "summary": "Stretch job search and drain dollar buffer."},
        },
    },
    "us_hou_20_h1b_at_will_layoff_60day_rule": {
        "title": "US At-Will Restructuring & 60-Day H-1B Grace Period Pressure",
        "description": "Restructuring gist enter Houston energy and tech offices - under US at-will rules, H-1B layoff leave strict 60-day window to transfer sponsor.",
        "choices": {
            "A": {"label": "Hold 6-Month Liquid USD Reserve & Warm Sponsor Contacts", "summary": "Kill layoff fear with solid backup readiness."},
            "B": {"label": "Lead High-Impact Project & Document Wins", "summary": "Strengthen internal value ahead of company review."},
            "C": {"label": "Ignore Signals & Lock Heavy Car/Flat Payments", "summary": "Raise panic heavily if restructuring hit your team."},
        },
    },
    "us_hou_21_401k_hsa_benefits_election": {
        "title": "30-Day US HR Benefits Window: PPO vs. HDHP+HSA & 401(k) Match",
        "description": "Inside first 30 days on your Houston job, HR require locking annual health plan (PPO vs. HDHP with HSA) plus company 401(k) retirement match.",
        "choices": {
            "A": {"label": "Lock Full 401(k) Employer Match & Balanced Health Plan", "summary": "Collect free company money and cap hospital surprise."},
            "B": {"label": "Pick Lower-Premium HDHP & Fund HSA Cash Buffer", "summary": "Cut monthly deductions while stacking tax-free medical cash."},
            "C": {"label": "Skip 401(k) Match & Pick Pricey Plan Blindly", "summary": "Leave free employer dollars behind all year."},
        },
    },

    # =========================================================================
    # DUBAI, UAE
    # =========================================================================
    "ae_dxb_16_dubai_tuition_instalment_cheque": {
        "title": "Dubai Campus Tuition Instalment & Annual Student Visa Renewal",
        "description": "Your Dubai university branch request next tuition payment alongside yearly university-sponsored student visa and Emirates ID renewal.",
        "choices": {
            "A": {"label": "Clear Tuition & Visa Renewal Ahead of Deadline", "summary": "Keep student residence visa and portal active smoothly."},
            "B": {"label": "Arrange Campus Finance Office Instalment Split", "summary": "Reduce heavy single-month AED outflow."},
            "C": {"label": "Wait Till Grace Period Warning", "summary": "Risk daily ICP fines and exam registration block."},
        },
    },
    "ae_dxb_17_student_dorm_vs_metro_commute": {
        "title": "Academic City Dorm Cost vs. Deira Flat + RTA Metro Commute",
        "description": "Dubai student dorm rent high well, tempting a move to cheaper shared flat in Deira or Al Nahda with longer RTA Metro and feeder bus ride.",
        "choices": {
            "A": {"label": "Share Verified Flat Near Metro With Course Mates", "summary": "Trim monthly rent well while keeping Metro ride manageable."},
            "B": {"label": "Stay Inside Campus Dorm Through Exam Term", "summary": "Protect reading hours and dodge outdoor summer heat."},
            "C": {"label": "Move Far From Metro & Take Daily Taxis", "summary": "Chop away rent savings inside Careem/taxi fares."},
        },
    },
    "ae_dxb_18_dubai_job_hunter_bedspace_fatigue": {
        "title": "Crowded Bedspace Fatigue & Dubai Networking Hustle",
        "description": "Chasing roles around DIFC, Business Bay, and Media City from tight shared Dubai room wear down sleep, freshness, and daily AED transport money.",
        "choices": {
            "A": {"label": "Work From Free Dubai Libraries & Focused LinkedIn", "summary": "Protect quiet focus without paying pricey cafe bills."},
            "B": {"label": "Upgrade to Cleaner 2-Person Room Near Metro", "summary": "Spend modest extra AED so you rest well before interviews."},
            "C": {"label": "Waka Door-to-Door Inside 43°C Heat Without Referrals", "summary": "Drain strength and taxi money with very few callbacks."},
        },
    },
    "ae_dxb_19_attestation_mofa_degree_rush": {
        "title": "Urgent UAE MOFA & Naija Degree Attestation for Work Permit",
        "description": "Dubai employer ready to run your MoHRE skilled work permit, but require Nigerian degree stamped by Nigeria Foreign Affairs, UAE Embassy, and UAE MOFA.",
        "choices": {
            "A": {"label": "Pay Express Verified Attestation Courier Sharp-Sharp", "summary": "Lock skilled Dubai job before hiring window close."},
            "B": {"label": "Ask HR Start Standard Bridge Title While Attesting", "summary": "Enter payroll faster while documents dey clear."},
            "C": {"label": "Delay Attestation Hoping HR Go Ignore Am", "summary": "Risk MoHRE work-permit rejection and losing job offer."},
        },
    },
    "ae_dxb_20_uae_6month_probation_notice_law": {
        "title": "UAE 6-Month Probation Notice Law & Early Switch Rules",
        "description": "Under UAE Labour Law, 6-month probation carry 14-day termination notice - and switching UAE company inside probation trigger 1-month notice and cost rules.",
        "choices": {
            "A": {"label": "Clear 6-Month Probation Cleanly & Build WPS History", "summary": "Unlock full UAE worker rights and stronger bank credit."},
            "B": {"label": "Read MoHRE Contract Carefully Before Any Move", "summary": "Avoid recruitment-cost dispute inside Year 1."},
            "C": {"label": "Resign Sharp-Sharp Mid-Probation Without Offer", "summary": "Trigger visa cancellation clock and recruitment fee wahala."},
        },
    },
    "ae_dxb_21_dubai_family_visit_visa_hosting": {
        "title": "Relatives Ask You Sponsor Dubai Visit Visas & Host Dem",
        "description": "Since you earn tax-free AED on residence visa, people from Lagos ask you sponsor 30-day UAE visit visas, tickets, and hosting right before rent cheque clear.",
        "choices": {
            "A": {"label": "Set Clear Budget & Co-Share Trip After Rent Cheque", "summary": "Welcome family warmly without shaking Ejari account."},
            "B": {"label": "Pay Full Visas, Tickets & Dubai Mall Outings Solo", "summary": "Make family happy while taking big bite out of AED reserve."},
            "C": {"label": "Explain Year-1 Cheque Commitments & Plan Year 2", "summary": "Guard financial runway while managing family feelings."},
        },
    },

    # =========================================================================
    # DUBLIN, IRELAND
    # =========================================================================
    "ie_dub_16_dublin_college_exam_attendance_85": {
        "title": "Irish Stamp 2 Mandatory 85% Class Attendance vs. Shift Money",
        "description": "Your Dublin school remind Stamp 2 students say ISD require at least 85% attendance and exam passes for IRP renewal - capping weekday shift flexibility.",
        "choices": {
            "A": {"label": "Guard 85%+ Attendance & Work Weekend Shifts Only", "summary": "Keep Stamp 2 renewal and Stamp 1G route spotless."},
            "B": {"label": "Swap Weekday Shifts With Coworkers Early", "summary": "Keep class record and 20-hour pay balanced cleanly."},
            "C": {"label": "Skip Classes Go Chase Extra Shifts", "summary": "Risk school reporting poor attendance to ISD Immigration."},
        },
    },
    "ie_dub_17_student_private_medical_renewal": {
        "title": "Student Private Medical Insurance & Annual €300 IRP Renewal",
        "description": "Renewing Irish Stamp 2 residence stay need both active private student medical cover and the €300 statutory IRP fee.",
        "choices": {
            "A": {"label": "Renew Policy & Submit ISD Online Renewal Early", "summary": "Keep Irish stay continuous with zero deadline panic."},
            "B": {"label": "Compare Accredited Student Medical Plans", "summary": "Cut annual premium while meeting ISD minimum cover."},
            "C": {"label": "Wait Till Final Week Before IRP Expire", "summary": "Risk rejected paperwork and temporary work pause."},
        },
    },
    "ie_dub_18_stamp1g_clock_irish_market": {
        "title": "Stamp 1G Graduate Clock vs. Long Dublin Corporate Interviews",
        "description": "Months dey move on your Stamp 1G graduate stay while Dublin multinationals run 4-stage interviews and steep room rent keep debiting.",
        "choices": {
            "A": {"label": "Push Weekly Employee Referrals Across Silicon Docks", "summary": "Speed up interview callbacks through warm Irish networks."},
            "B": {"label": "Pay for Irish CV Tuning & Interview Coaching", "summary": "Boost conversion rate for Critical Skills sponsored roles."},
            "C": {"label": "Apply Slowly Waiting on Only One Company", "summary": "Burn precious Stamp 1G months and Euro savings."},
        },
    },
    "ie_dub_19_dublin_temp_agency_hours_dip": {
        "title": "Dublin Relief Agency Hours Drop While Room Rent Stay High",
        "description": "Your care or hospitality relief agency cut weekly hours during quiet Dublin fortnight, forcing steep shared-room rent onto savings.",
        "choices": {
            "A": {"label": "Join Second Accredited Dublin Agency Sharp-Sharp", "summary": "Keep weekly Euro shift hours steady across care/retail."},
            "B": {"label": "Draw From EUR Buffer & Push Salaried Interviews", "summary": "Guard strength to close permanent Critical Skills offer."},
            "C": {"label": "Delay Paying Shared-House Utility Split", "summary": "Trigger flatmate tension and landlord wahala."},
        },
    },
    "ie_dub_20_critical_skills_12month_tie": {
        "title": "Critical Skills Permit Probation & Initial Sponsor Tie",
        "description": "On Irish Critical Skills Permit in Dublin, you normally stay with sponsoring company through initial period - making 6-month probation top focus.",
        "choices": {
            "A": {"label": "Set Clear 6-Month Probation Targets With Manager", "summary": "Pass probation cleanly and stay right on Stamp 4 track."},
            "B": {"label": "Take Role Certification to Ramp Fast", "summary": "Spend modest Euro once to shine inside Dublin team."},
            "C": {"label": "Overwork Quietly Without Raising Blockers", "summary": "Push stress high through your first damp Irish winter."},
        },
    },
    "ie_dub_21_irish_prsi_pension_bik_setup": {
        "title": "Irish Benefit-in-Kind (BIK) Tax on Company Private Health Plan",
        "description": "Your Dublin employer pay VHI/Laya health cover - sweet perk, until you see Irish Revenue deduct small Benefit-in-Kind (BIK) tax on monthly payslip.",
        "choices": {
            "A": {"label": "Claim Medical Insurance Tax Relief on Revenue", "summary": "Recover part of BIK cleanly while keeping private hospital cover."},
            "B": {"label": "Keep Full Plan & Budget Small Monthly BIK Tax", "summary": "Stay shielded from out-of-pocket Dublin GP and clinic fees."},
            "C": {"label": "Drop Company Health Plan to Save Small BIK Tax", "summary": "Expose yourself to heavy private medical bills later."},
        },
    },

    # =========================================================================
    # SYDNEY, AUSTRALIA
    # =========================================================================
    "au_syd_16_coe_tuition_census_date": {
        "title": "Sydney University Census Date & CoE Tuition Instalment",
        "description": "Semester census date reach alongside international tuition bill at your Sydney uni - missing am fit put your Confirmation of Enrolment (CoE) at risk.",
        "choices": {
            "A": {"label": "Pay Tuition Instalment Before Census Date Reach", "summary": "Keep CoE and Subclass 500 student visa 100% secure."},
            "B": {"label": "Apply Official University Payment Instalment Plan", "summary": "Spread AUD tuition payment cleanly across semester."},
            "C": {"label": "Miss Census Date & Trigger Admin Hold", "summary": "Collect late charges and urgent visa compliance stress."},
        },
    },
    "au_syd_17_oshc_extension_and_textbooks": {
        "title": "Sydney Clinical/Lab Placement Gear & OSHC Check",
        "description": "Your course ask mandatory placement uniform, NSW police/WWCC clearance, and textbooks right as mid-semester assignments choke.",
        "choices": {
            "A": {"label": "Buy Used Textbooks & Do NSW Clearances Early", "summary": "Save upfront AUD while securing placement slot cleanly."},
            "B": {"label": "Buy Brand-New Campus Bookstore Kit", "summary": "Fast setup at higher immediate AUD bill."},
            "C": {"label": "Delay Clearance Till Placement Week", "summary": "Risk losing mandatory course placement hours."},
        },
    },
    "au_syd_18_nsw_regional_points_vs_sydney": {
        "title": "PTE Academic & Skills Assessment Push for Australian Jobs",
        "description": "Tight Sydney hiring and migration points push you weigh paying AUD for PTE Academic or formal skills assessment to open permanent roles.",
        "choices": {
            "A": {"label": "Complete Skills Assessment Early for Permanent Roles", "summary": "Boost both Sydney job offers and skilled visa points."},
            "B": {"label": "Keep Casual Shift Cash & Prep Free Online First", "summary": "Guard AUD buffer while studying for Superior English score."},
            "C": {"label": "Keep Postponing While Paying Steep Weekly Rent", "summary": "Stretch casual-work limbo inside expensive Sydney."},
        },
    },
    "au_syd_19_casual_roster_cancellation_sydney": {
        "title": "Western Sydney Casual Roster Cut & Zero Paid Sick Leave",
        "description": "Slow week hit your Western Sydney warehouse/hospitality job - as casual worker, roster drop with zero guaranteed hours or paid sick leave.",
        "choices": {
            "A": {"label": "Add Second Casual Employer (Aged Care / Events)", "summary": "Keep weekly AUD earnings smooth without gap."},
            "B": {"label": "Use Casual Loading Reserve Pay Weekly Rent", "summary": "Stay calm and use free days chase permanent interviews."},
            "C": {"label": "Enter Unprotected Cash-in-Hand Shifts", "summary": "Risk underpayment and Fair Work trouble."},
        },
    },
    "au_syd_20_subclass_482_sponsor_lock": {
        "title": "Subclass 482 Sponsored Visa Probation & OVHC Continuity",
        "description": "Working in Sydney on employer-sponsored Subclass 482 visa mean passing 6-month probation cleanly while keeping mandatory OVHC cover active.",
        "choices": {
            "A": {"label": "Align 6-Month Probation KPIs & Auto-Pay OVHC", "summary": "Protect visa compliance and lock permanent job standing."},
            "B": {"label": "Build Local Australian Industry Network Early", "summary": "Create long-term career options across Sydney."},
            "C": {"label": "Grind Nonstop Overtime Without Rest Days", "summary": "Push fatigue high inside your first Sydney year."},
        },
    },
    "au_syd_21_salary_packaging_and_super_cap": {
        "title": "Australian Salary Packaging Boost Your Net Take-Home Pay",
        "description": "Now your Sydney salaried job active, HR invite you activate ATO-compliant salary packaging (big win in NSW Health/NFP) or Super optimization.",
        "choices": {
            "A": {"label": "Activate Compliant Salary Packaging for Rent/Living", "summary": "Raise monthly net AUD take-home legally under ATO rules."},
            "B": {"label": "Stick to Standard PAYG & Direct Savings to Buffer", "summary": "Zero admin stress with steady monthly cashflow."},
            "C": {"label": "Ignore Benefits Briefing Whole Year", "summary": "Leave legal Australian tax savings untouched."},
        },
    },

    # =========================================================================
    # KIGALI, RWANDA
    # =========================================================================
    "rw_kgl_16_kigali_campus_housing_vs_remera": {
        "title": "Kigali Campus Hostel vs. Shared RWF Apartment in Remera",
        "description": "University hostel close to campus convenient, while shared RWF flat in Remera or Kimironko slash monthly student housing burn well.",
        "choices": {
            "A": {"label": "Share RWF Flat in Remera With Course Mates", "summary": "Cut monthly housing cost while riding cheap Tap&Go bus."},
            "B": {"label": "Stay Inside Campus Hostel Through Heavy Term", "summary": "Save commute time with steady campus light and fibre."},
            "C": {"label": "Rent Solo Furnished Studio Around Nyarutarama", "summary": "Push monthly RWF burn way above student budget."},
        },
    },
    "rw_kgl_17_student_permit_renewal_dgie": {
        "title": "Annual Rwandan Student Permit Renewal on IremboGov",
        "description": "Your Rwandan student permit near annual renewal - requiring fresh university enrolment letter, medical cover proof, and IremboGov billing payment.",
        "choices": {
            "A": {"label": "Upload Enrolment Letter & Renew Early on IremboGov", "summary": "Keep legal student stay smooth with zero rush."},
            "B": {"label": "Use Campus International Office Batch Filing", "summary": "Avoid document mistakes with university guidance."},
            "C": {"label": "Miss Renewal Window After Semester Exam", "summary": "Risk DGIE late-renewal surcharge."},
        },
    },
    "rw_kgl_18_kigali_expat_permit_sponsor_hunt": {
        "title": "Work Permit Sponsorship Filter Among Local Kigali Firms",
        "description": "Small local Kigali companies dey slow to sponsor foreign work permit unless role sit inside Rwanda scarce skills - steering focus to NGOs and tech hubs.",
        "choices": {
            "A": {"label": "Target Pan-African NGOs, Fintechs & Norrsken Hubs", "summary": "Focus on employers experienced with DGIE foreign permits."},
            "B": {"label": "Pitch Short Paid Pilot Project Prove Value", "summary": "Turn hesitant Kigali founders into solid sponsors."},
            "C": {"label": "Apply Only to Local Junior Job Listings", "summary": "Stretch job hunt while RWF savings keep dropping."},
        },
    },
    "rw_kgl_19_coworking_hub_burn_kigali": {
        "title": "Kigali Coworking Pass, Networking Coffee & Moto Costs",
        "description": "Showing face at Norrsken, Westerwelle, and Impact Hub open strong leads - but coworking passes and daily moto climbs across Kigali hills add up.",
        "choices": {
            "A": {"label": "Attend Free Hub Demo Days & Work From Home Fibre", "summary": "Build solid Kigali network without heavy monthly desk rent."},
            "B": {"label": "Buy 10-Day Flex Coworking Pass for Client Meetings", "summary": "Balance sharp visibility with disciplined RWF spending."},
            "C": {"label": "Pay Full Private Desk Plus Daily Yego Cab", "summary": "Drain RWF runway much faster than budgeted."},
        },
    },
    "rw_kgl_20_rwanda_work_permit_probation_rra": {
        "title": "Kigali Employment Probation & Checking RRA TIN + RSSB",
        "description": "During formal Kigali probation, you confirm say HR register your RRA TIN and remit monthly RSSB pension and maternity contributions cleanly.",
        "choices": {
            "A": {"label": "Verify RRA TIN & RSSB Ishema Statement Early", "summary": "Protect tax clearance and smooth future permit renewal."},
            "B": {"label": "Deliver 90-Day Goals & Audit Payslip Quarterly", "summary": "Clear probation sharply with light admin stress."},
            "C": {"label": "Never Check Statutory Remittances in Year 1", "summary": "Risk surprise tax-clearance issues at renewal time."},
        },
    },
    "rw_kgl_21_kigali_regional_travel_per_diem": {
        "title": "East Africa Regional Work Trip & Travel Per Diem Bonus",
        "description": "Your Kigali company send you on 2-week regional project sprint to Nairobi/Kampala - bringing paid travel per diems and leadership visibility.",
        "choices": {
            "A": {"label": "Lead Sprint & Save Unused Per Diem in RWF Reserve", "summary": "Boost cash buffer and strengthen promotion case."},
            "B": {"label": "Use Trip Build Pan-African Industry Network", "summary": "Turn work travel into lasting regional career leverage."},
            "C": {"label": "Overcommit Back-to-Back Without Rest", "summary": "Collect per diem while pushing mid-year fatigue up."},
        },
    },
}
