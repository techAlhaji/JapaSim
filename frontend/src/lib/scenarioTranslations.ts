// Auto-synced from backend/data/scenarios & backend/data/scenario_pidgin.py
// Allows instant live English <-> Nigerian Pidgin switching mid-simulation
// without altering deterministic financial calculations or resetting progress.
import type { LanguageType } from "./types";

export interface LocalizedChoiceText {
  label: string;
  summary: string;
}

export interface LocalizedScenarioLang {
  title: string;
  description: string;
  choices: Record<string, LocalizedChoiceText>;
}

export interface BilingualScenarioEntry {
  en: LocalizedScenarioLang;
  pg: LocalizedScenarioLang;
}

export const SCENARIO_TRANSLATIONS: Record<string, BilingualScenarioEntry> = {
  "uk_man_01_evisa_share_code_delay": {
    "en": {
      "title": "UKVI eVisa Share Code Verification Delay on Flat Move-In",
      "description": "Your Manchester letting agent requires a live GOV.UK Right to Rent Share Code before releasing keys, but a passport-link mismatch in your UKVI account delays generation for several days.",
      "choices": {
        "A": {
          "label": "Extend Short-Stay & Escalate UKVI",
          "summary": "Pay for extra nights while resolving UKVI account link online."
        },
        "B": {
          "label": "Stay With Diaspora Contact Temporarily",
          "summary": "Pause hotel spend and commute while Share Code clears."
        },
        "C": {
          "label": "Request Landlord Checking Service",
          "summary": "Ask agent to use Home Office Landlord Checking Service."
        }
      }
    },
    "pg": {
      "title": "UKVI eVisa Share Code Delay When You Wan Collect House Key",
      "description": "Your Manchester letting agent need live GOV.UK Right to Rent Share Code before dem release key, but passport-link issue inside your UKVI account hold am back for some days.",
      "choices": {
        "A": {
          "label": "Extend Short-Stay & Push UKVI Matter",
          "summary": "Pay for extra hotel/Airbnb nights while you dey sort UKVI account link online."
        },
        "B": {
          "label": "Crash With Naija Person Small Time",
          "summary": "Pause hotel spending and waka from friend place while Share Code clear."
        },
        "C": {
          "label": "Ask Landlord to Use Home Office Checking Service",
          "summary": "Tell agent make dem verify your status via Home Office Landlord Checking Service."
        }
      }
    }
  },
  "uk_man_02_council_tax_student_exemption": {
    "en": {
      "title": "Manchester City Council Tax Bill Arrives Before Student Exemption",
      "description": "Manchester City Council issues a full monthly Council Tax demand for your flat because your university student-status certificate has not yet been uploaded to the council portal.",
      "choices": {
        "A": {
          "label": "Submit Student Exemption / Single Discount",
          "summary": "Upload university letter or apply for 25% single-occupier discount immediately."
        },
        "B": {
          "label": "Pay First Instalment While Processing",
          "summary": "Pay initial bill to avoid reminder notice and claim credit later."
        },
        "C": {
          "label": "Delay Response Until Reminder",
          "summary": "Ignore first demand letter and risk statutory payment-plan loss."
        }
      }
    },
    "pg": {
      "title": "Manchester Council Tax Bill Land Before Student Exemption Ready",
      "description": "Manchester City Council send full monthly Council Tax bill come your flat because your university student-status letter never reach dem portal.",
      "choices": {
        "A": {
          "label": "Submit Student Exemption or 25% Single Discount",
          "summary": "Upload your school letter or apply for 25% solo-tenant discount sharp-sharp."
        },
        "B": {
          "label": "Pay First Month While Paper Dey Process",
          "summary": "Clear first bill make reminder letter no come, then collect credit back later."
        },
        "C": {
          "label": "Leave Letter Until Dem Send Warning",
          "summary": "Ignore first demand letter and risk losing monthly instalment plan."
        }
      }
    }
  },
  "uk_man_03_hmrc_emergency_tax": {
    "en": {
      "title": "HMRC Emergency Tax Code (0T/BR) on First UK Payslip",
      "description": "Your first Manchester payroll runs before your National Insurance Number and HMRC starter checklist are reconciled, resulting in temporary Emergency Tax withholding.",
      "choices": {
        "A": {
          "label": "Update HMRC Personal Tax Account",
          "summary": "Verify employment details online with HMRC so next payroll refunds overpaid tax."
        },
        "B": {
          "label": "Dip Into Emergency Runway",
          "summary": "Cover Month-1 bills from Naira-converted buffer while awaiting payroll adjustment."
        },
        "C": {
          "label": "Take Extra Shifts Immediately",
          "summary": "Work extra hours within visa cap to bridge the cashflow gap."
        }
      }
    },
    "pg": {
      "title": "HMRC Emergency Tax (0T/BR) Chop Your First UK Payslip",
      "description": "Your first Manchester salary drop before your National Insurance Number and HMRC starter form balance, so dem cut heavy temporary Emergency Tax.",
      "choices": {
        "A": {
          "label": "Update Your HMRC Personal Tax Account",
          "summary": "Confirm your job details online with HMRC make next payroll refund the extra tax."
        },
        "B": {
          "label": "Use Emergency Buffer Cover Month-1 Bills",
          "summary": "Manage Naira-to-Pound reserve pay bills while you wait for payroll adjustment."
        },
        "C": {
          "label": "Pick Up Extra Legal Shifts Sharp-Sharp",
          "summary": "Work extra hours inside your visa limit to cover the cash shortfall."
        }
      }
    }
  },
  "uk_man_04_deposit_scheme_check": {
    "en": {
      "title": "5-Week Tenancy Deposit Protection Verification",
      "description": "Under England's Tenant Fees Act, your refundable deposit is capped at 5 weeks' rent and must be protected in a government-approved scheme (DPS, MyDeposits, or TDS) within 30 days.",
      "choices": {
        "A": {
          "label": "Verify Deposit Certificate & Prescribed Info",
          "summary": "Confirm TDS/DPS registration within 30 days to protect refund rights."
        },
        "B": {
          "label": "Pay Zero-Deposit Insurance Alternative",
          "summary": "Reduce upfront cash bite with a non-refundable insurance fee."
        },
        "C": {
          "label": "Skip Inventory Photos on Move-In",
          "summary": "Save time on arrival but increase end-of-lease deduction risk."
        }
      }
    },
    "pg": {
      "title": "Check Say Your 5-Week Rent Deposit Enter Govt Escrow Scheme",
      "description": "Under England Tenant Fees Act, refundable deposit no fit pass 5 weeks rent, and landlord must lock am inside approved scheme (DPS, MyDeposits, or TDS) within 30 days.",
      "choices": {
        "A": {
          "label": "Confirm Deposit Paperwork & Govt Scheme Info",
          "summary": "Confirm TDS/DPS registration within 30 days make your refund safe later."
        },
        "B": {
          "label": "Use Zero-Deposit Insurance Option",
          "summary": "Reduce heavy upfront cash by paying non-refundable insurance fee."
        },
        "C": {
          "label": "Skip Move-In Inventory Pictures",
          "summary": "Save time on arrival day, but risk unfair deposit deduction when you pack out."
        }
      }
    }
  },
  "uk_man_05_winter_energy_cap_spike": {
    "en": {
      "title": "Greater Manchester Winter Heating & Ofgem Price Cap Adjustment",
      "description": "Cold, damp winter months in Manchester drive up gas and electricity consumption in older terraced housing just as the quarterly Ofgem energy price cap resets.",
      "choices": {
        "A": {
          "label": "Keep Heating Steady & Absorb Bill",
          "summary": "Prevent damp/mould and protect health at higher monthly cost."
        },
        "B": {
          "label": "Submit Regular Meter Readings & Time Heating",
          "summary": "Avoid inflated estimated bills and run heating during peak cold hours."
        },
        "C": {
          "label": "Cut Heating Sharply to Save Cash",
          "summary": "Lower utility spend but risk damp condensation and winter illness."
        }
      }
    },
    "pg": {
      "title": "Manchester Winter Cold & Ofgem Energy Price Cap Jump",
      "description": "Heavy winter cold and rain for Manchester push gas and light usage up inside old brick houses just as Ofgem quarterly energy price cap reset.",
      "choices": {
        "A": {
          "label": "Leave Heater Steady & Absorb the Bill",
          "summary": "Prevent wall damp/mould and protect your health even though monthly bill go rise."
        },
        "B": {
          "label": "Submit Meter Reading & Time Your Heater",
          "summary": "Stop inflated estimated bills and run heat mostly for peak cold hours."
        },
        "C": {
          "label": "Off Heater Well-Well to Save Cash",
          "summary": "Cut utility spend, but damp condensation and cold sickness fit show."
        }
      }
    }
  },
  "uk_man_06_bee_network_commute_pass": {
    "en": {
      "title": "Bee Network Bus & Metrolink Commute Cost Optimization",
      "description": "Daily contactless fares between South Manchester, university campuses, and Salford Quays add up quickly unless you match your commute to Bee Network weekly/monthly passes.",
      "choices": {
        "A": {
          "label": "Switch to Monthly Bee Network Pass",
          "summary": "Lock predictable capped monthly transport spend."
        },
        "B": {
          "label": "Pay-As-You-Go Contactless Tap",
          "summary": "Flexible for hybrid remote/campus schedules."
        },
        "C": {
          "label": "Walk & Cycle in Manchester Rain",
          "summary": "Cut transit spend while adding wet-weather commute fatigue."
        }
      }
    },
    "pg": {
      "title": "Manage Bee Network Bus & Metrolink Transport Money",
      "description": "Daily contactless tap between South Manchester, campus, and Salford Quays dey chop money fast unless you lock Bee Network weekly or monthly pass.",
      "choices": {
        "A": {
          "label": "Buy Monthly Bee Network Pass",
          "summary": "Lock steady capped monthly transport budget without surprise."
        },
        "B": {
          "label": "Use Pay-As-You-Go Contactless Tap",
          "summary": "Better flexibility if you dey work hybrid or go campus few days."
        },
        "C": {
          "label": "Waka & Ride Bicycle Inside Manchester Rain",
          "summary": "Save transport money well, though wet-weather waka go tire you."
        }
      }
    }
  },
  "uk_man_07_nhs_gp_and_dental_access": {
    "en": {
      "title": "NHS GP Registration & Private vs. NHS Dental Care Gap",
      "description": "Registering with a Manchester GP is free under your IHS coverage, but finding an NHS dentist accepting new adult patients proves difficult when a sudden toothache strikes.",
      "choices": {
        "A": {
          "label": "Book Private Manchester Emergency Dentist",
          "summary": "Resolve pain same-day at higher out-of-pocket cost."
        },
        "B": {
          "label": "Call NHS 111 for Urgent Dental Slot",
          "summary": "Lower statutory Band charge with wait-time uncertainty."
        },
        "C": {
          "label": "Delay Treatment With Over-the-Counter Relief",
          "summary": "Preserve cash short-term but risk escalating dental pain."
        }
      }
    },
    "pg": {
      "title": "NHS GP Registration & Private Dentist Wahala for Toothache",
      "description": "Registering with Manchester GP free under your IHS cover, but finding NHS dentist wey dey accept new adult patient hard when wicked toothache suddenly catch you.",
      "choices": {
        "A": {
          "label": "Pay Private Emergency Dentist for Manchester",
          "summary": "Sort pain same day sharp-sharp at higher out-of-pocket pound bill."
        },
        "B": {
          "label": "Call NHS 111 Ask Urgent Dentist Slot",
          "summary": "Pay lower NHS Band fee, even though waiting queue fit take time."
        },
        "C": {
          "label": "Manage With Pharmacy Painkillers Small Time",
          "summary": "Hold your cash for now, but risk the toothache growing worse."
        }
      }
    }
  },
  "uk_man_08_student_20hr_work_cap": {
    "en": {
      "title": "UK Student Visa 20-Hour Term-Time Work Cap Compliance",
      "description": "Your Manchester warehouse or care-shift manager offers extra overtime shifts during term time, but working above your Student visa 20-hour weekly cap risks visa curtailment.",
      "choices": {
        "A": {
          "label": "Strictly Enforce 20-Hour Cap",
          "summary": "Turn down excess term-time shifts and protect immigration status."
        },
        "B": {
          "label": "Schedule Extra Hours for Official Vacation",
          "summary": "Agree to pick up full-time shifts only during university holiday dates."
        },
        "C": {
          "label": "Request Higher-Hourly Campus Role",
          "summary": "Apply for better-paid university ambassador/lab work within 20 hours."
        }
      }
    },
    "pg": {
      "title": "UK Student Visa 20-Hour Term-Time Work Rule Warning",
      "description": "Your Manchester warehouse or care manager offer you extra overtime during school term, but passing your Student visa 20-hour weekly cap fit spoil your visa.",
      "choices": {
        "A": {
          "label": "Hold Line Strictly at 20 Hours/Week",
          "summary": "Reject excess term shifts to keep your UK immigration record clean."
        },
        "B": {
          "label": "Shift Full-Time Hours to Official Holiday",
          "summary": "Agree to take heavy shifts only inside university official vacation dates."
        },
        "C": {
          "label": "Apply Higher-Pay Campus Role (Within 20 Hrs)",
          "summary": "Find better hourly student ambassador or lab work inside legal limit."
        }
      }
    }
  },
  "uk_man_09_uk_credit_history_barrier": {
    "en": {
      "title": "Zero UK Credit File Triggers Upfront Rent or Guarantor Request",
      "description": "With no UK credit history or UK-based guarantor, a Manchester landlord asks for several months of rent upfront or a third-party guarantor service.",
      "choices": {
        "A": {
          "label": "Use University/Employer Reference & Negotiate",
          "summary": "Provide offer letter, CAS, and bank statements to secure monthly payments."
        },
        "B": {
          "label": "Use Approved Rent Guarantor Service",
          "summary": "Pay a guarantor fee to avoid locking 6 months of Naira savings upfront."
        },
        "C": {
          "label": "Start in Verified SpareRoom / PBSA Lodging",
          "summary": "Build UK address & bank history before taking a direct flat lease."
        }
      }
    },
    "pg": {
      "title": "No UK Credit Score Make Landlord Ask Upfront Rent or Guarantor",
      "description": "Because you never get UK credit history or UK guarantor, Manchester landlord ask for months of rent upfront or third-party guarantor company.",
      "choices": {
        "A": {
          "label": "Use School/Employer Letter & Negotiate Monthly Pay",
          "summary": "Present CAS, job offer, and bank statement so landlord allow monthly rent."
        },
        "B": {
          "label": "Pay Approved Rent Guarantor Company",
          "summary": "Pay guarantor fee instead of locking 6 months Naira savings down at once."
        },
        "C": {
          "label": "Start With Verified SpareRoom or Student Hall",
          "summary": "Build UK address and bank history first before signing solo flat."
        }
      }
    }
  },
  "uk_man_10_uk_bank_proof_of_address": {
    "en": {
      "title": "High-Street Bank Proof-of-Address Loop on Arrival",
      "description": "A traditional UK high-street bank asks for a UK utility bill or tenancy agreement before opening a current account, while your letting agent prefers a UK bank account for direct debit.",
      "choices": {
        "A": {
          "label": "Open Regulated UK Digital Bank First",
          "summary": "Use passport and eVisa to obtain a UK sort code and account number quickly."
        },
        "B": {
          "label": "Request University/Employer Bank Letter",
          "summary": "Use official Manchester institution letter at a high-street branch."
        },
        "C": {
          "label": "Continue Using Nigerian Domiciliary Card",
          "summary": "Pay higher international FX conversion fees while waiting."
        }
      }
    },
    "pg": {
      "title": "High-Street Bank Proof-of-Address Loop When You Land",
      "description": "Big UK bank want utility bill or tenancy agreement before dem open account, while letting agent want UK bank direct debit before giving you flat.",
      "choices": {
        "A": {
          "label": "Open UK Digital Bank First With Passport",
          "summary": "Use passport and eVisa get UK sort code and account number sharp-sharp."
        },
        "B": {
          "label": "Collect Official School/Employer Bank Letter",
          "summary": "Carry university or workplace introduction letter go high-street branch."
        },
        "C": {
          "label": "Keep Spending From Nigerian Dom Card",
          "summary": "Absorb higher foreign exchange conversion charges while you wait."
        }
      }
    }
  },
  "uk_man_11_naira_fx_remittance_pressure": {
    "en": {
      "title": "Lagos Family Medical Support Request Amid NGN/GBP Volatility",
      "description": "Relatives back in Lagos face an urgent hospital bill and ask for support in pounds while NGN/GBP exchange spreads widen on remittance apps.",
      "choices": {
        "A": {
          "label": "Send Full Requested Support via Licensed IMTO",
          "summary": "Relieve family pressure immediately at a notable hit to GBP runway."
        },
        "B": {
          "label": "Send Budgeted Portion & Explain UK Burn",
          "summary": "Contribute within a strict monthly remittance cap."
        },
        "C": {
          "label": "Coordinate Split Support With Siblings",
          "summary": "Pool contributions across relatives so no single person breaks rent."
        }
      }
    },
    "pg": {
      "title": "Urgent Lagos Hospital Billing Meet Naira/Pound FX Swing",
      "description": "Family back for Lagos get urgent hospital bill and ask you for pounds support just as NGN/GBP exchange spread widen for transfer apps.",
      "choices": {
        "A": {
          "label": "Send Full Requested Money via Licensed IMTO",
          "summary": "Solve family urgency immediately, though your GBP runway go drop well."
        },
        "B": {
          "label": "Send Part Inside Budget & Explain UK Expenses",
          "summary": "Support home strictly within your monthly remittance limit."
        },
        "C": {
          "label": "Share the Bill With Other Relatives",
          "summary": "Join hand with siblings so rent money no go finish for one person head."
        }
      }
    }
  },
  "uk_man_12_manchester_winter_homesickness": {
    "en": {
      "title": "Dark 4 PM Winter Sunsets & Newcomer Isolation in Manchester",
      "description": "Weeks of grey Manchester drizzle and 4 PM sunsets trigger seasonal fatigue and homesickness, affecting study focus and job-search momentum.",
      "choices": {
        "A": {
          "label": "Connect With Manchester Nigerian & Campus Groups",
          "summary": "Join local Nigerian student/professional community and Moston/Moss Side food run."
        },
        "B": {
          "label": "Book Free NHS Talking Therapies / Student Wellbeing",
          "summary": "Use free university or NHS wellbeing support plus daily vitamin D."
        },
        "C": {
          "label": "Power Through Solo in Your Room",
          "summary": "Spend zero cash but allow isolation and fatigue to build."
        }
      }
    },
    "pg": {
      "title": "4 PM Winter Darkness & Diaspora Loneliness for Manchester",
      "description": "Weeks of grey Manchester rain and 4 PM nightfall bring heavy fatigue and homesickness, dey slow down study and job applications.",
      "choices": {
        "A": {
          "label": "Link Up With Naija & Campus Community Groups",
          "summary": "Connect with local Nigerians for warmth, fellowship, and Naija food run."
        },
        "B": {
          "label": "Use Free NHS Wellbeing / Student Support",
          "summary": "Book free campus/NHS support sessions and take daily Vitamin D."
        },
        "C": {
          "label": "Lock Yourself Inside Room Grind Solo",
          "summary": "You no spend money, but isolation and mental stress go rise fast."
        }
      }
    }
  },
  "uk_man_13_hmrc_tax_refund": {
    "en": {
      "title": "HMRC PAYE Overpaid Tax Refund After Code Correction",
      "description": "After correcting your starter tax code and linking your National Insurance Number, HMRC issues a PAYE refund directly through payroll or bank transfer.",
      "choices": {
        "A": {
          "label": "Park Full Refund in 3-Month Emergency Reserve",
          "summary": "Strengthen UK cash buffer against winter bills."
        },
        "B": {
          "label": "Pre-Fund Annual Railcard & Winter Gear",
          "summary": "Reduce recurring commute and heating costs."
        },
        "C": {
          "label": "Split Between Savings & Family Remittance",
          "summary": "Balance personal buffer and support back home."
        }
      }
    },
    "pg": {
      "title": "HMRC PAYE Tax Refund Land After Tax Code Balance",
      "description": "After fixing your starter tax code and linking your National Insurance Number, HMRC refund overpaid PAYE money inside your payroll or bank.",
      "choices": {
        "A": {
          "label": "Lock Full Refund Inside 3-Month Emergency Reserve",
          "summary": "Strengthen your UK safety net against winter energy and rent shocks."
        },
        "B": {
          "label": "Pre-Fund Annual Railcard & Proper Winter Gear",
          "summary": "Cut recurring commute fares and protect against cold weather."
        },
        "C": {
          "label": "Split Between Savings & Home Support",
          "summary": "Boost emergency buffer and still help family small back home."
        }
      }
    }
  },
  "uk_man_14_graduate_or_skilled_role_offer": {
    "en": {
      "title": "Manchester Tech / NHS / Engineering Permanent Offer Upgrade",
      "description": "Following months of UK-formatted CV tailoring and networking in Manchester's Northern Quarter or Salford Quays, you receive a stronger salaried contract.",
      "choices": {
        "A": {
          "label": "Accept Offer & Keep Lean Living Burn",
          "summary": "Channel the net pay jump straight into building a 3-month GBP buffer."
        },
        "B": {
          "label": "Negotiate Hybrid Working Days",
          "summary": "Cut weekly Bee Network commute costs and fatigue."
        },
        "C": {
          "label": "Upgrade Immediately to Solo City-Centre Flat",
          "summary": "Improve comfort while raising monthly fixed burn."
        }
      }
    },
    "pg": {
      "title": "Strong Manchester Tech / NHS / Engineering Permanent Offer",
      "description": "After months of UK-style CV tuning and networking around Northern Quarter and Salford Quays, better salaried contract finally land.",
      "choices": {
        "A": {
          "label": "Accept Offer & Keep Living Costs Lean",
          "summary": "Channel higher monthly salary straight to 3-month GBP emergency reserve."
        },
        "B": {
          "label": "Negotiate Hybrid Remote Days",
          "summary": "Reduce weekly Bee Network fares and daily commute tiredness."
        },
        "C": {
          "label": "Move Sharp-Sharp to Solo City-Centre Flat",
          "summary": "Upgrade comfort fast, though fixed monthly rent go jump high."
        }
      }
    }
  },
  "uk_man_15_university_hardship_or_merit_bursary": {
    "en": {
      "title": "University Cost-of-Living Bursary or Paid Research Assistantship",
      "description": "Your Manchester university announces an open round for student cost-of-living support grants and paid departmental assistant roles compliant with Student visa hours.",
      "choices": {
        "A": {
          "label": "Apply With Full Budget Documentation",
          "summary": "Submit verified bank statements for university bursary assessment."
        },
        "B": {
          "label": "Take Paid Departmental Research Role",
          "summary": "Earn steady campus income while strengthening CV."
        },
        "C": {
          "label": "Join Free Campus Pantry & Career Mentoring",
          "summary": "Lower monthly grocery spend and prepare for Graduate route."
        }
      }
    },
    "pg": {
      "title": "Manchester University Cost-of-Living Grant or Paid Research Role",
      "description": "Your university open application for student hardship/cost-of-living support grant and paid departmental assistant jobs inside visa work hours.",
      "choices": {
        "A": {
          "label": "Apply With Full Budget & Bank Proof",
          "summary": "Submit clear bank statements for official university bursary review."
        },
        "B": {
          "label": "Take Paid Campus Research Assistant Job",
          "summary": "Earn clean monthly pay while adding UK experience to your CV."
        },
        "C": {
          "label": "Use Free Campus Pantry & Career Coaching",
          "summary": "Trim grocery spend and prepare well for Graduate route jobs."
        }
      }
    }
  },
  "uk_man_16_tuition_instalment_fx_squeeze": {
    "en": {
      "title": "UK University Tuition Instalment Meets NGN/GBP FX Spread Jump",
      "description": "Your Manchester university's second-semester international tuition instalment falls due while Naira-to-Pound transfer spreads widen—missing the deadline risks library and portal access suspension.",
      "choices": {
        "A": {
          "label": "Pay Instalment Early via Licensed Tuition Platform",
          "summary": "Clear university portal hold cleanly while absorbing GBP cash hit."
        },
        "B": {
          "label": "Request University Finance Instalment Extension Plan",
          "summary": "Split the payment across extra weeks with admin follow-up."
        },
        "C": {
          "label": "Delay Payment Hoping Naira Recovers",
          "summary": "Risk late-payment surcharge and university portal lock."
        }
      }
    },
    "pg": {
      "title": "UK School Fees Instalment Jam Naira/Pound FX Spread Jump",
      "description": "Your Manchester university second-semester tuition instalment don due as Naira-to-Pound rate spread widen—if you miss am, school fit lock library and portal.",
      "choices": {
        "A": {
          "label": "Pay Tuition Sharp-Sharp via Approved Portal",
          "summary": "Clear school hold cleanly even though pound balance go drop."
        },
        "B": {
          "label": "Ask University Finance Office for Extra Split",
          "summary": "Spread payment across extra weeks with small admin follow-up."
        },
        "C": {
          "label": "Delay Payment Hoping Say Naira Go Rise",
          "summary": "Risk late penalty fee and school portal suspension."
        }
      }
    }
  },
  "uk_man_17_dissertation_vs_night_shifts": {
    "en": {
      "title": "Manchester Dissertation Deadline Clashes With Weekend Shifts",
      "description": "Your MSc dissertation submission in Manchester lands the same fortnight your agency offers lucrative weekend care shifts within your 20-hour Student visa cap.",
      "choices": {
        "A": {
          "label": "Pause Shifts One Week to Submit Strong Dissertation",
          "summary": "Protect academic standing and Graduate Route eligibility."
        },
        "B": {
          "label": "Take Half Shifts & Finish Research Late Nights",
          "summary": "Earn partial cash boost while managing tight sleep."
        },
        "C": {
          "label": "Work Full 20-Hr Night Shifts & Rush Submission",
          "summary": "Maximize immediate GBP pay at high academic burnout risk."
        }
      }
    },
    "pg": {
      "title": "Manchester Dissertation Deadline Jam Weekend Care Shifts",
      "description": "Your MSc dissertation submission land same fortnight agency offer sweet weekend shifts inside your 20-hour Student visa cap.",
      "choices": {
        "A": {
          "label": "Pause Shifts One Week Finish Strong Dissertation",
          "summary": "Protect grades and your future Graduate Route visa."
        },
        "B": {
          "label": "Run Half Shifts & Type Research Late Night",
          "summary": "Collect small cash while managing tight sleep."
        },
        "C": {
          "label": "Work Full 20-Hr Night Shifts & Rush Paper",
          "summary": "Collect full pound pay with heavy academic burnout risk."
        }
      }
    }
  },
  "uk_man_18_cos_sponsorship_salary_wall": {
    "en": {
      "title": "UK Skilled Worker CoS Minimum Salary Threshold Screening",
      "description": "Two promising Manchester interviews stall when HR confirms the role's salary falls below the UK Skilled Worker visa sponsorship threshold, forcing you to refocus on licensed sponsors.",
      "choices": {
        "A": {
          "label": "Filter Strictly by Official UK Register of Licensed Sponsors",
          "summary": "Target NHS Trusts, Manchester tech firms, and verified CoS sponsors."
        },
        "B": {
          "label": "Invest in UK Industry Certification to Hit Salary Band",
          "summary": "Spend upfront GBP to qualify for higher-tier sponsored roles."
        },
        "C": {
          "label": "Keep Applying Blindly to Small Unlicensed Firms",
          "summary": "Burn weeks of job-hunt energy and savings runway."
        }
      }
    },
    "pg": {
      "title": "UK Skilled Worker CoS Minimum Salary Threshold Block",
      "description": "Two solid Manchester interviews pause once HR confirm say salary no reach UK Skilled Worker visa sponsorship threshold, forcing sharper focus.",
      "choices": {
        "A": {
          "label": "Filter Strictly Inside UK Licensed Sponsor List",
          "summary": "Target NHS Trusts, Manchester tech firms, and verified CoS companies."
        },
        "B": {
          "label": "Pay UK Certification to Climb Salary Band",
          "summary": "Invest upfront pounds to qualify for higher sponsored roles."
        },
        "C": {
          "label": "Keep Sending CVs to Small Unlicensed Firms",
          "summary": "Waste weeks of job-hunt strength and cash runway."
        }
      }
    }
  },
  "uk_man_19_zero_hour_agency_shift_cut": {
    "en": {
      "title": "Greater Manchester Zero-Hours Agency Cuts Weekly Shifts",
      "description": "After a quiet retail week around Trafford Park, your temp agency cancels three scheduled zero-hour shifts at short notice, creating an immediate cashflow dip.",
      "choices": {
        "A": {
          "label": "Register With Two Backup Manchester Agencies Immediately",
          "summary": "Diversify shift sources across logistics, events, and care."
        },
        "B": {
          "label": "Cover Shortfall From GBP Buffer & Focus on Interviews",
          "summary": "Use emergency savings to keep full-time job search moving."
        },
        "C": {
          "label": "Wait Passively for Original Agency to Call Back",
          "summary": "Lose another week of income while fixed rent keeps running."
        }
      }
    },
    "pg": {
      "title": "Greater Manchester Zero-Hours Agency Cut Your Weekly Shifts",
      "description": "After quiet week around Trafford Park, your temp agency cancel three zero-hour shifts sharply without notice, creating sudden cash gap.",
      "choices": {
        "A": {
          "label": "Register Two Backup Manchester Agencies Sharp-Sharp",
          "summary": "Spread shift chances across warehouse, events, and care."
        },
        "B": {
          "label": "Use Pound Buffer & Focus on Full-Time Interviews",
          "summary": "Let savings hold rent while pushing main job search."
        },
        "C": {
          "label": "Sit Down Wait for Old Agency to Call Back",
          "summary": "Lose extra week pay while fixed rent still dey count."
        }
      }
    }
  },
  "uk_man_20_uk_workplace_pension_auto_enrol": {
    "en": {
      "title": "UK Workplace Pension Auto-Enrolment Deducts 5% After Month 3",
      "description": "At Month 3, your Manchester employer auto-enrols you into the UK workplace pension (5% employee contribution plus 3% employer match), trimming your monthly net GBP payslip.",
      "choices": {
        "A": {
          "label": "Stay Enrolled & Capture Free 3% Employer Pension Match",
          "summary": "Keep long-term tax-relieved wealth building intact."
        },
        "B": {
          "label": "Trim Discretionary Spend to Offset 5% Payslip Dip",
          "summary": "Adjust monthly budget cleanly without sacrificing employer match."
        },
        "C": {
          "label": "Opt Out Temporarily to Maximize Short-Term Cash",
          "summary": "Preserve monthly cashflow now while forfeiting free employer match."
        }
      }
    },
    "pg": {
      "title": "UK Workplace Pension Auto-Enrol Cut 5% From Month-3 Payslip",
      "description": "At Month 3, your Manchester company auto-enrol you for UK workplace pension (5% your pay + 3% free company match), trimming monthly take-home small.",
      "choices": {
        "A": {
          "label": "Stay Inside Pension & Collect Free 3% Employer Match",
          "summary": "Keep tax-free long-term savings growing steady."
        },
        "B": {
          "label": "Trim Small Flex Spending Cover the 5% Dip",
          "summary": "Balance budget smoothly without throwing away company match."
        },
        "C": {
          "label": "Opt Out Small Time to Hold Full Monthly Cash",
          "summary": "Protect short-term pounds, though you miss free 3% match."
        }
      }
    }
  },
  "uk_man_21_skilled_worker_probation_lockin": {
    "en": {
      "title": "6-Month Sponsored Probation & 60-Day Visa Curtailment Pressure",
      "description": "Your Manchester team enters a demanding delivery sprint right before your 6-month probation review—knowing a Skilled Worker termination triggers a 60-day UKVI curtailment window.",
      "choices": {
        "A": {
          "label": "Schedule Clear Probation Check-Ins & Document Deliverables",
          "summary": "Pass probation smoothly without burning out."
        },
        "B": {
          "label": "Pay for Fast UK Domain Coaching & Put In Extra Hours",
          "summary": "Invest small cash to lock strong review and salary step-up."
        },
        "C": {
          "label": "Grind 60-Hour Weeks Solo Without Feedback",
          "summary": "Pass sprint at heavy personal stress and fatigue cost."
        }
      }
    },
    "pg": {
      "title": "6-Month UK Sponsored Probation & 60-Day Curtailment Pressure",
      "description": "Your Manchester team enter tight sprint just before 6-month probation review—and you know Skilled Worker job loss trigger 60-day UKVI clock.",
      "choices": {
        "A": {
          "label": "Lock Clear Check-Ins With Manager & Document Work",
          "summary": "Pass probation cleanly without destroying your health."
        },
        "B": {
          "label": "Invest Small Cash in UK Domain Coaching",
          "summary": "Sharpen delivery fast for strong review and pay rise."
        },
        "C": {
          "label": "Grind 60-Hour Weeks Quietly Without Asking Help",
          "summary": "Deliver sprint while pushing stress and fatigue way up."
        }
      }
    }
  },
  "ca_tor_01_sin_application_onboarding": {
    "en": {
      "title": "Service Canada SIN Processing & Temporary '9'-Series Onboarding",
      "description": "You need your 9-digit Social Insurance Number from Service Canada before your first Toronto employer can finalize payroll and T4 reporting.",
      "choices": {
        "A": {
          "label": "Visit Service Canada In-Person With Permit",
          "summary": "Obtain your SIN confirmation letter same day at a Toronto Service Canada centre."
        },
        "B": {
          "label": "Apply Online & Wait for Mail",
          "summary": "Avoid queues but wait 10–15 business days for confirmation."
        },
        "C": {
          "label": "Delay Until Job Offer Arrives",
          "summary": "Risk onboarding slowdown once an offer is signed."
        }
      }
    },
    "pg": {
      "title": "Service Canada SIN Card & '9'-Series Number Onboarding",
      "description": "You need your 9-digit Social Insurance Number from Service Canada before your first Toronto employer fit complete payroll and T4 tax reporting.",
      "choices": {
        "A": {
          "label": "Walk Enter Service Canada Office With Permit",
          "summary": "Collect SIN confirmation letter same day at Toronto Service Canada centre."
        },
        "B": {
          "label": "Apply Online & Wait for Post Mail",
          "summary": "Skip office queue, but wait 10–15 working days for paper confirmation."
        },
        "C": {
          "label": "Wait Until Job Offer Show First",
          "summary": "Risk slow HR onboarding once offer letter drop."
        }
      }
    }
  },
  "ca_tor_02_ohip_vs_uhip_coverage_gap": {
    "en": {
      "title": "OHIP Eligibility Check vs. Mandatory UHIP / Private Bridge Coverage",
      "description": "You discover that while Permanent Residents and eligible full-time Ontario workers can apply immediately for OHIP, international students and non-qualifying permit holders rely on UHIP or private insurance.",
      "choices": {
        "A": {
          "label": "Verify OHIP / UHIP Enrollment Immediately",
          "summary": "Confirm active provincial or university coverage before any clinic visit."
        },
        "B": {
          "label": "Purchase Short-Term Private Bridge Plan",
          "summary": "Cover interim gap while awaiting qualifying full-time employment letter."
        },
        "C": {
          "label": "Go Uninsured While Job Hunting",
          "summary": "Save upfront cash but expose yourself to high Ontario hospital billing."
        }
      }
    },
    "pg": {
      "title": "OHIP Coverage Rules vs. Mandatory UHIP / Private Insurance Bridge",
      "description": "While PR holders and eligible full-time Ontario workers fit apply for OHIP immediately, students and temporary permit holders gats rely on UHIP or private bridge cover.",
      "choices": {
        "A": {
          "label": "Confirm Active OHIP or UHIP Coverage Sharp-Sharp",
          "summary": "Verify your provincial or school health plan before any clinic matter show."
        },
        "B": {
          "label": "Buy Short-Term Private Bridge Insurance",
          "summary": "Protect yourself while waiting for full-time employment letter."
        },
        "C": {
          "label": "Waka Without Health Cover While Job Hunting",
          "summary": "Save cash upfront, but Ontario hospital emergency bill fit wipe savings."
        }
      }
    }
  },
  "ca_tor_03_illegal_damage_deposit_demand": {
    "en": {
      "title": "Toronto Landlord Requests Extra Damage Deposit Beyond LMR",
      "description": "While house-hunting in North York or Scarborough, a landlord asks for a separate damage deposit on top of First and Last Month's Rent—which is prohibited under Ontario's Residential Tenancies Act.",
      "choices": {
        "A": {
          "label": "Cite Ontario Standard Lease & Decline Extra Fee",
          "summary": "Insist on Ontario Standard Form of Lease with lawful LMR only."
        },
        "B": {
          "label": "Walk Away & Target Purpose-Built Rental",
          "summary": "Spend extra days searching to rent from a compliant corporate landlord."
        },
        "C": {
          "label": "Pay Extra Unlawful Fee Under Pressure",
          "summary": "Lock the room quickly while losing cash and risking LTB dispute later."
        }
      }
    },
    "pg": {
      "title": "Toronto Landlord Ask Extra Damage Deposit On Top LMR",
      "description": "During house hunting for North York or Scarborough, landlord ask separate damage deposit plus First & Last Month Rent—wey Ontario Residential Tenancies Act no allow.",
      "choices": {
        "A": {
          "label": "Stand on Ontario Standard Lease & Refuse Extra Fee",
          "summary": "Insist on Ontario Standard Form of Lease with legal Last Month Rent only."
        },
        "B": {
          "label": "Leave Am & Find Registered Apartment Building",
          "summary": "Search few extra days to rent from compliant corporate landlord."
        },
        "C": {
          "label": "Pay the Unlawful Deposit Under Pressure",
          "summary": "Lock room quick, but lose extra cash and face LTB recovery stress later."
        }
      }
    }
  },
  "ca_tor_04_ontario_hst_checkout_shock": {
    "en": {
      "title": "13% Ontario HST & Customary Tipping Inflate Monthly Budget",
      "description": "Everyday Toronto purchases—household setup, telecom, dining, and winter gear—consistently ring up 13% higher than shelf tags due to Ontario's Harmonized Sales Tax plus service tipping.",
      "choices": {
        "A": {
          "label": "Prioritize Zero-Rated Basic Groceries & Home Cooking",
          "summary": "Shift spend toward HST-exempt staples and discount grocers (No Frills/FreshCo)."
        },
        "B": {
          "label": "Buy Second-Hand Setup Essentials",
          "summary": "Source furniture and winter items via local resale markets."
        },
        "C": {
          "label": "Keep Eating Out & Buying New Retail",
          "summary": "Absorb recurring 13% HST + 15–18% tipping overhead."
        }
      }
    },
    "pg": {
      "title": "13% Ontario HST Tax & Tipping Culture Scatter Monthly Budget",
      "description": "Everyday Toronto buying—home setup, phone plan, eating out, winter coat—always add 13% Ontario Harmonized Sales Tax at checkout plus expected service tipping.",
      "choices": {
        "A": {
          "label": "Buy Tax-Exempt Basic Food & Cook at Home",
          "summary": "Focus on zero-HST staples from No Frills or FreshCo and cook steady."
        },
        "B": {
          "label": "Buy Clean Second-Hand Furniture & Setup Items",
          "summary": "Use local resale groups for winter and room setup essentials."
        },
        "C": {
          "label": "Keep Eating Out & Buying Brand-New Retail",
          "summary": "Carry continuous 13% HST plus 15–18% tipping extra cost."
        }
      }
    }
  },
  "ca_tor_05_canadian_experience_barrier": {
    "en": {
      "title": "'Canadian Experience' Screening & Credential Licensing Delay",
      "description": "Despite strong Nigerian work experience, Toronto recruiters filter out unfamiliar employers or require formal ECA/provincial licensing before interviewing for regulated roles.",
      "choices": {
        "A": {
          "label": "Enroll in Free Ontario Newcomer Bridging Program",
          "summary": "Access government-funded mentorship and Canadian-style resume coaching."
        },
        "B": {
          "label": "Start Survival Role While Pursuing Licensing",
          "summary": "Stabilize monthly cashflow while preparing for Ontario certification exams."
        },
        "C": {
          "label": "Hold Out Only for Senior Role Without Local Network",
          "summary": "Preserve study time while burning through CAD savings faster."
        }
      }
    },
    "pg": {
      "title": "'Canadian Experience' Filter & Licensing Verification Delay",
      "description": "Even with solid Naija career track record, Toronto recruiters dey filter unfamiliar companies or ask for formal ECA/provincial licence before full-time interviews.",
      "choices": {
        "A": {
          "label": "Join Free Ontario Newcomer Bridging Program",
          "summary": "Get govt-funded mentorship and Canadian-format CV coaching."
        },
        "B": {
          "label": "Pick Up Survival Role While Doing Licensing",
          "summary": "Steady monthly cashflow while writing Ontario professional exams."
        },
        "C": {
          "label": "Wait Strictly for Senior Role Without Network",
          "summary": "Keep full study focus, though CAD savings go burn faster."
        }
      }
    }
  },
  "ca_tor_06_subzero_winter_gear_and_heating": {
    "en": {
      "title": "Toronto Sub-Zero Polar Vortex Gear & Hydro/Heating Spike",
      "description": "Temperatures plunge below -15°C in January, forcing proper waterproof winter boots and insulated coat purchases alongside elevated winter electricity/heating charges.",
      "choices": {
        "A": {
          "label": "Invest in Rated Sub-Zero Boots & Coat Once",
          "summary": "Protect health and commute safety through winter."
        },
        "B": {
          "label": "Shop End-of-Season / Outlet & Layer Smartly",
          "summary": "Cut gear spend significantly while staying warm."
        },
        "C": {
          "label": "Rely on Light Jacket & Rideshares in Snow",
          "summary": "Avoid coat spend upfront but trigger steep surge rideshare bills."
        }
      }
    },
    "pg": {
      "title": "Toronto -15°C Polar Vortex Gear & Winter Hydro/Heat Spike",
      "description": "January temperature drop pass -15°C, forcing proper waterproof snow boots and thermal parka alongside higher winter electricity and heating bills.",
      "choices": {
        "A": {
          "label": "Buy Solid Rated Snow Boots & Winter Parka Once",
          "summary": "Stay safe and healthy across freezing GTA sidewalks."
        },
        "B": {
          "label": "Hunt End-of-Season / Outlet & Layer Clothes",
          "summary": "Save plenty CAD on winter gear while staying warm."
        },
        "C": {
          "label": "Use Light Jacket & Take Uber Inside Snow",
          "summary": "Dodge coat spend now, but surge rideshare fares go chop account."
        }
      }
    }
  },
  "ca_tor_07_ttc_presto_commute_budget": {
    "en": {
      "title": "TTC & GO Transit PRESTO Commute Optimization",
      "description": "Living in more affordable GTA suburbs (Brampton, Mississauga, Scarborough) lowers rent but stacks GO Transit and TTC fares onto your monthly PRESTO card.",
      "choices": {
        "A": {
          "label": "Use PRESTO With Ontario One Fare Transfers",
          "summary": "Avoid double-paying when transferring between GO Transit and TTC."
        },
        "B": {
          "label": "Load TTC Monthly Pass / Post-Secondary Pass",
          "summary": "Lock fixed monthly cost for high-frequency Toronto riders."
        },
        "C": {
          "label": "Mix Rideshares During Winter Delays",
          "summary": "Save commute time at significantly higher monthly transport cost."
        }
      }
    },
    "pg": {
      "title": "TTC & GO Transit PRESTO Commute Budget Planning",
      "description": "Staying inside cheaper GTA areas like Brampton, Mississauga, or Scarborough lower rent, but GO Transit + TTC PRESTO fares stack up if you no plan transfers.",
      "choices": {
        "A": {
          "label": "Use PRESTO With Ontario One Fare Transfer",
          "summary": "Stop double-paying when switching between GO Transit and TTC."
        },
        "B": {
          "label": "Load Monthly TTC Pass or Student Pass",
          "summary": "Fix steady monthly transport cost if you commute almost daily."
        },
        "C": {
          "label": "Add Rideshares Whenever Winter Delay Show",
          "summary": "Cut commute stress, though monthly transport bill go climb sharply."
        }
      }
    }
  },
  "ca_tor_08_student_off_campus_hours": {
    "en": {
      "title": "IRCC Off-Campus Study Permit Work-Hour Limit",
      "description": "During regular academic semesters, your study permit restricts off-campus work hours under current IRCC rules—requiring tight budgeting between classes and shifts.",
      "choices": {
        "A": {
          "label": "Stay Strictly Within IRCC Weekly Cap",
          "summary": "Protect Post-Graduation Work Permit (PGWP) eligibility."
        },
        "B": {
          "label": "Add Eligible On-Campus Hours",
          "summary": "Supplement off-campus hours legally through university employment."
        },
        "C": {
          "label": "Maximize Full-Time Hours on Scheduled Breaks",
          "summary": "Build cash buffer legally during official academic breaks."
        }
      }
    },
    "pg": {
      "title": "IRCC Study Permit Off-Campus Work Hour Limit",
      "description": "During regular school terms, your Canadian study permit cap off-campus weekly work hours under IRCC rules—so you must balance shift money and class time.",
      "choices": {
        "A": {
          "label": "Stay Strictly Under IRCC Weekly Hour Cap",
          "summary": "Protect your Post-Graduation Work Permit (PGWP) future."
        },
        "B": {
          "label": "Add Legal On-Campus University Shift Hours",
          "summary": "Top up pay legally through campus jobs outside off-campus cap."
        },
        "C": {
          "label": "Work Full-Time During Official Scheduled Breaks",
          "summary": "Stack CAD reserve legally during school term holidays."
        }
      }
    }
  },
  "ca_tor_09_canadian_credit_card_build": {
    "en": {
      "title": "Newcomer Banking Package & Secured Canadian Credit Setup",
      "description": "Without a Canadian credit score, securing future apartments and postpaid mobile plans is harder; major Canadian banks offer newcomer banking bundles with starter credit cards.",
      "choices": {
        "A": {
          "label": "Open Newcomer No-Fee Account & Low-Limit Card",
          "summary": "Pay full statement balance monthly to build Equifax/TransUnion score safely."
        },
        "B": {
          "label": "Use Debit-Only Cash Budgeting",
          "summary": "Avoid credit debt risk while delaying Canadian credit score build."
        },
        "C": {
          "label": "Carry Credit Balance to Cover Living Deficit",
          "summary": "Bridge short-term bills at high Canadian credit card APR."
        }
      }
    },
    "pg": {
      "title": "Newcomer Bank Bundle & Building Canadian Credit History",
      "description": "Without Canadian credit score, renting next flat or getting phone contract hard; major Toronto banks offer newcomer accounts with starter credit cards.",
      "choices": {
        "A": {
          "label": "Open No-Fee Newcomer Account & Pay Card in Full",
          "summary": "Pay full statement every month to build clean Equifax/TransUnion score."
        },
        "B": {
          "label": "Stick to Debit Card Only",
          "summary": "Zero credit card interest risk, though building Canadian credit go slow."
        },
        "C": {
          "label": "Carry Credit Card Balance Cover Monthly Deficit",
          "summary": "Patch bills fast today, but heavy Canadian APR interest go accumulate."
        }
      }
    }
  },
  "ca_tor_10_dental_and_prescription_gap": {
    "en": {
      "title": "Out-of-Pocket Dental & Prescription Costs Outside OHIP",
      "description": "Even with OHIP, routine prescription medications, vision care, and dental treatment are generally not covered unless you have employer extended benefits or student union insurance.",
      "choices": {
        "A": {
          "label": "Use Student Union / Employer Extended Benefits",
          "summary": "Claim 70–80% reimbursement through existing supplemental plan."
        },
        "B": {
          "label": "Visit University Dental Clinic / Community Clinic",
          "summary": "Lower cash fee with student-supervised care."
        },
        "C": {
          "label": "Pay Full Private Toronto Clinic Rate",
          "summary": "Fast treatment with immediate hit to CAD savings."
        }
      }
    },
    "pg": {
      "title": "Dental & Prescription Drug Bills Outside OHIP Cover",
      "description": "Even when OHIP cover doctor visits, normal prescription medicine, eye glasses, and dental work no dey inside OHIP unless employer or student insurance cover am.",
      "choices": {
        "A": {
          "label": "Claim Through Student Union or Employer Plan",
          "summary": "Recover 70–80% cost via your supplemental health insurance."
        },
        "B": {
          "label": "Use University or Community Dental Clinic",
          "summary": "Pay much smaller fee with supervised dental care."
        },
        "C": {
          "label": "Pay Full Private Toronto Clinic Charge",
          "summary": "Quick treatment, immediate bite inside CAD savings."
        }
      }
    }
  },
  "ca_tor_11_diaspora_remittance_cad_ngn": {
    "en": {
      "title": "Family Tuition & Home Support Request in Lagos",
      "description": "Family members in Nigeria request support for a sibling's school fees while you are still rebuilding your Toronto emergency fund.",
      "choices": {
        "A": {
          "label": "Send Full Requested Amount",
          "summary": "Support family immediately while shrinking Toronto rent buffer."
        },
        "B": {
          "label": "Set Transparent Monthly Diaspora Budget",
          "summary": "Send an affordable partial amount and communicate CAD cost reality."
        },
        "C": {
          "label": "Defer Until First Full-Time Paycheck",
          "summary": "Protect rent solvency now while managing family expectations."
        }
      }
    },
    "pg": {
      "title": "Lagos Sibling School Fees Request Meet Tight Toronto Buffer",
      "description": "Family back for Naija ask for urgent school fees support right when you still dey build your Toronto emergency cash reserve.",
      "choices": {
        "A": {
          "label": "Send Full Requested Amount Immediately",
          "summary": "Ease family worry sharp-sharp, though your rent cushion go shrink."
        },
        "B": {
          "label": "Send Honest Partial Amount Inside Budget",
          "summary": "Help inside your real capacity and explain Canadian living costs."
        },
        "C": {
          "label": "Pause Until Next Full-Time Paycheck Clear",
          "summary": "Protect Toronto rent first while managing expectations gently."
        }
      }
    }
  },
  "ca_tor_12_winter_isolation_and_community": {
    "en": {
      "title": "Long Toronto Winter Isolation & Newcomer Burnout",
      "description": "Months of freezing windchill and remote job applications leave you drained and isolated from your usual Lagos social energy.",
      "choices": {
        "A": {
          "label": "Join Nigerian-Canadian Tech/Community Network",
          "summary": "Build warm referrals and local friendships in GTA."
        },
        "B": {
          "label": "Visit African Grocery & Host Potluck Dinner",
          "summary": "Share modest food costs with peers to lift morale."
        },
        "C": {
          "label": "Isolate & Apply Solo 12 Hours Daily",
          "summary": "Save zero-dollar spend while accelerating burnout."
        }
      }
    },
    "pg": {
      "title": "Long Freezing Toronto Winter & Solo Job-Hunt Fatigue",
      "description": "Months of biting windchill and sending online CVs solo drain your spirit compared to lively Lagos community life.",
      "choices": {
        "A": {
          "label": "Plug Into Nigerian-Canadian Tech & Church Circles",
          "summary": "Build warm job referrals and solid community support across GTA."
        },
        "B": {
          "label": "Cook Naija Potluck Dinner With Few Friends",
          "summary": "Share small grocery cost and lift spirit with familiar food."
        },
        "C": {
          "label": "Stay Isolated Sending Applications 12 Hrs Daily",
          "summary": "Spend zero dollars, but burnout and stress go climb sharp-sharp."
        }
      }
    }
  },
  "ca_tor_13_cra_gst_hst_and_trillium_credit": {
    "en": {
      "title": "CRA GST/HST Credit & Ontario Trillium Benefit Direct Deposit",
      "description": "Because you filed your Canadian newcomer tax return with the CRA, you receive tax-free quarterly GST/HST and monthly Ontario Trillium Benefit rebates.",
      "choices": {
        "A": {
          "label": "Route Rebates Directly Into Emergency Fund",
          "summary": "Build post-Year-1 3-month CAD reserve."
        },
        "B": {
          "label": "Apply Toward Winter Hydro & PRESTO Pass",
          "summary": "Offset recurring Toronto utility and transit costs."
        },
        "C": {
          "label": "Use for Professional Certification Exam Fee",
          "summary": "Accelerate Canadian credential recognition."
        }
      }
    },
    "pg": {
      "title": "CRA GST/HST Credit & Ontario Trillium Rebate Enter Account",
      "description": "Because you file your Canadian newcomer tax return with CRA, tax-free quarterly GST/HST and monthly Ontario Trillium Benefit money start dropping.",
      "choices": {
        "A": {
          "label": "Move Full Rebate Straight to Emergency Fund",
          "summary": "Build your post-Year-1 three-month CAD safety reserve."
        },
        "B": {
          "label": "Use Rebate Offset Hydro & PRESTO Pass",
          "summary": "Reduce recurring monthly Toronto utility and commute pressure."
        },
        "C": {
          "label": "Pay for Licensing / Certification Exam Fee",
          "summary": "Speed up your Canadian credential approval."
        }
      }
    }
  },
  "ca_tor_14_canadian_career_breakthrough": {
    "en": {
      "title": "Full-Time Toronto Salaried Role With Extended Health Benefits",
      "description": "A warm referral from a Toronto professional meetup lands you a full-time role with regular bi-weekly CAD salary and employer dental/prescription benefits.",
      "choices": {
        "A": {
          "label": "Lock Offer & Maintain Lean GTA Housing",
          "summary": "Rapidly rebuild 3-month CAD emergency cushion."
        },
        "B": {
          "label": "Enroll in Employer RRSP Match & Benefits",
          "summary": "Capture employer matching and lower dental/medical risk."
        },
        "C": {
          "label": "Move Closer to Downtown Core",
          "summary": "Cut commute hours while accepting higher monthly rent."
        }
      }
    },
    "pg": {
      "title": "Full-Time Toronto Salaried Role With Extended Dental/Drug Benefits",
      "description": "One referral from Toronto networking meetup convert to full-time bi-weekly CAD salary with employer dental and prescription insurance.",
      "choices": {
        "A": {
          "label": "Lock Offer & Maintain Modest GTA Rent",
          "summary": "Grow 3-month emergency fund fast while income step up."
        },
        "B": {
          "label": "Activate Employer RRSP Match & Health Plan",
          "summary": "Collect employer retirement matching and cut out-of-pocket medical bills."
        },
        "C": {
          "label": "Upgrade to Downtown Condo Near Union Station",
          "summary": "Save commute time, but monthly fixed rent go jump heavily."
        }
      }
    }
  },
  "ca_tor_15_lmr_interest_and_coop_grant": {
    "en": {
      "title": "Paid Co-op Work Term or University Entrance Bursary",
      "description": "Your Toronto college or university confirms a paid co-op placement or international student bursary, strengthening your cash runway legally.",
      "choices": {
        "A": {
          "label": "Accept Paid Co-op & Save Surplus",
          "summary": "Gain Canadian experience while funding next semester's rent."
        },
        "B": {
          "label": "Apply Bursary Directly to Tuition Balance",
          "summary": "Reduce NGN-to-CAD tuition FX exposure."
        },
        "C": {
          "label": "Combine With On-Campus Mentorship",
          "summary": "Position for post-graduation full-time conversion."
        }
      }
    },
    "pg": {
      "title": "Paid Co-op Placement or University Student Bursary Approved",
      "description": "Your Toronto college or university approve paid co-op placement or international student bursary, adding steady legal fuel to your cash runway.",
      "choices": {
        "A": {
          "label": "Take Paid Co-op & Save Extra Earnings",
          "summary": "Gain Canadian work history while funding next term rent."
        },
        "B": {
          "label": "Push Bursary Straight Into Tuition Balance",
          "summary": "Reduce pressure of converting Naira to CAD for school fees."
        },
        "C": {
          "label": "Combine With Campus Career Mentorship",
          "summary": "Set up strong full-time conversion before graduation."
        }
      }
    }
  },
  "ca_tor_16_international_tuition_fx_due": {
    "en": {
      "title": "Ontario College/University International Tuition Deadline & FX Hit",
      "description": "Next semester's international student tuition instalment is due at your Toronto institution, and bank wire / Flywire CAD conversion costs bite hard into your Naira reserve.",
      "choices": {
        "A": {
          "label": "Settle Tuition Instalment Before Registrar Late Fee",
          "summary": "Keep course enrolment active and study permit compliant."
        },
        "B": {
          "label": "Arrange Official Student Financial Aid Instalment Plan",
          "summary": "Spread payment pressure across the semester cleanly."
        },
        "C": {
          "label": "Miss Deadline & Incur Registrar Late Penalty",
          "summary": "Add avoidable CAD penalty fees and enrolment hold stress."
        }
      }
    },
    "pg": {
      "title": "Ontario College International Tuition Due & Wire FX Bite",
      "description": "Next semester international tuition drop at your Toronto school, and bank/Flywire CAD transfer fees chop hard into Naira reserve.",
      "choices": {
        "A": {
          "label": "Clear Tuition Before Registrar Late Fee Drop",
          "summary": "Keep course registration active and study permit safe."
        },
        "B": {
          "label": "Apply Official Financial Aid Instalment Split",
          "summary": "Spread tuition payment across semester cleanly."
        },
        "C": {
          "label": "Miss Deadline & Collect Registrar Late Charge",
          "summary": "Add avoidable CAD penalty and registration hold stress."
        }
      }
    }
  },
  "ca_tor_17_pgwp_fulltime_status_risk": {
    "en": {
      "title": "Full-Time Study Load Rule Protects Your Future PGWP",
      "description": "Midway through a tough Toronto winter term, you're tempted to drop a course to pick up extra shifts—but dropping below full-time status outside your final term can disqualify you from a PGWP.",
      "choices": {
        "A": {
          "label": "Keep Full-Time Enrolment & Use Free Campus Tutoring",
          "summary": "Protect Post-Graduation Work Permit eligibility completely."
        },
        "B": {
          "label": "Cut Shift Hours Briefly & Trim Discretionary Budget",
          "summary": "Tighten spending for 3 weeks to pass every required course."
        },
        "C": {
          "label": "Overload Shifts & Barely Scrape Assignments",
          "summary": "Spike academic burnout while risking course failure."
        }
      }
    },
    "pg": {
      "title": "Full-Time Study Load Rule Guard Your Future PGWP",
      "description": "Inside tough Toronto winter term, mind dey tell you drop one course work more shifts—but dropping part-time fit scatter your PGWP eligibility.",
      "choices": {
        "A": {
          "label": "Keep Full-Time Load & Use Free Campus Tutoring",
          "summary": "Guard Post-Graduation Work Permit eligibility 100%."
        },
        "B": {
          "label": "Trim Shifts 3 Weeks & Tighten Flex Spending",
          "summary": "Pass every required course without touching legal status."
        },
        "C": {
          "label": "Push Heavy Shifts & Rush Coursework",
          "summary": "Spike burnout and risk failing core classes."
        }
      }
    }
  },
  "ca_tor_18_gta_survival_gig_winter_slump": {
    "en": {
      "title": "Post-Holiday GTA Retail & Delivery Shift Slump",
      "description": "After peak retail season in Toronto, part-time warehouse and courier shifts dry up across the GTA while monthly rent and TTC fares remain unchanged.",
      "choices": {
        "A": {
          "label": "Pivot Quickly to Hospital/Logistics Temp Agencies",
          "summary": "Stabilize survival shifts across North York and Mississauga."
        },
        "B": {
          "label": "Bridge Shortfall From CAD Buffer & Double Down on Interviews",
          "summary": "Use runway deliberately to land a full-time salaried role."
        },
        "C": {
          "label": "Rely Only on Low-Yield Delivery Apps in Freezing Snow",
          "summary": "Exhaust energy for thin post-expense CAD returns."
        }
      }
    },
    "pg": {
      "title": "Post-Holiday GTA Warehouse & Delivery Shift Slump",
      "description": "After holiday rush in Toronto, temp warehouse and courier shifts drop across GTA while monthly rent and TTC fares no budge.",
      "choices": {
        "A": {
          "label": "Switch Fast to Hospital & Logistics Temp Agencies",
          "summary": "Keep steady survival hours across North York and Mississauga."
        },
        "B": {
          "label": "Bridge From CAD Buffer & Push Salaried Interviews",
          "summary": "Use runway wisely to land permanent corporate role."
        },
        "C": {
          "label": "Stay Only on Slow Delivery Apps Inside Snow",
          "summary": "Drain body strength for tiny net CAD return."
        }
      }
    }
  },
  "ca_tor_19_express_entry_crs_ielts_retake": {
    "en": {
      "title": "Express Entry CRS Cut-Off Pushes CELPIP/IELTS or French Prep",
      "description": "Recent IRCC Express Entry draw scores stay high—forcing you to decide whether to spend CAD on a CELPIP/IELTS retake or structured French TEF coaching to stay competitive.",
      "choices": {
        "A": {
          "label": "Book CELPIP/IELTS Retake With Structured Self-Prep",
          "summary": "Boost CRS score cleanly at moderate exam fee."
        },
        "B": {
          "label": "Use Free Toronto Public Library French & Career Resources",
          "summary": "Save cash upfront while building long-term PR points."
        },
        "C": {
          "label": "Ignore Permit Expiry Timeline While Job Hunting",
          "summary": "Build mounting immigration anxiety later in Year 1."
        }
      }
    },
    "pg": {
      "title": "High Express Entry CRS Cut-Off Push CELPIP/IELTS or French Prep",
      "description": "Recent IRCC Express Entry draws stay high—making you weigh paying CAD for CELPIP/IELTS retake or structured French TEF lessons.",
      "choices": {
        "A": {
          "label": "Pay CELPIP/IELTS Retake After Solid Self-Prep",
          "summary": "Push CRS score higher with reasonable exam cost."
        },
        "B": {
          "label": "Use Free Toronto Public Library French & Job Labs",
          "summary": "Save cash today while building long-term PR points."
        },
        "C": {
          "label": "Ignore Permit Clock While Still Hunting Job",
          "summary": "Allow heavy immigration stress pile up later."
        }
      }
    }
  },
  "ca_tor_20_cpp_ei_payroll_deduction_surprise": {
    "en": {
      "title": "CPP & EI Statutory Payroll Deductions Trim Bi-Weekly Toronto Pay",
      "description": "Your salaried Toronto payslip deducts Canada Pension Plan (CPP), CPP2, and Employment Insurance (EI) alongside federal and Ontario tax—making net pay feel tighter until annual caps clear.",
      "choices": {
        "A": {
          "label": "Align Fixed Bills to True Bi-Weekly Net Paycheck",
          "summary": "Budget calmly on 2 paychecks/month and save the 2 extra annual paychecks."
        },
        "B": {
          "label": "Verify TD1 / TD1ON Tax Credit Forms With HR",
          "summary": "Ensure federal and Ontario personal credits are properly applied."
        },
        "C": {
          "label": "Overspend Assuming Gross Annual Salary Equals Net",
          "summary": "Create avoidable monthly credit-card pressure."
        }
      }
    },
    "pg": {
      "title": "CPP & EI Statutory Cuts Shrink Bi-Weekly Toronto Paycheck",
      "description": "Your salaried Toronto payslip deduct Canada Pension Plan (CPP) and Employment Insurance (EI) plus tax—making net pay feel tighter early in the year.",
      "choices": {
        "A": {
          "label": "Budget Strictly on 2 Net Paychecks Per Month",
          "summary": "Stay calm and bank the 2 bonus bi-weekly paychecks each year."
        },
        "B": {
          "label": "Check TD1 / TD1ON Tax Credit Forms With HR",
          "summary": "Confirm federal and Ontario tax credits active properly."
        },
        "C": {
          "label": "Spend Like Gross Annual Salary Na Net Cash",
          "summary": "Run avoidable monthly credit-card pressure."
        }
      }
    }
  },
  "ca_tor_21_toronto_corporate_probation_sprint": {
    "en": {
      "title": "90-Day Ontario Corporate Probation & Closed-Permit Expectations",
      "description": "Your first 90 days at a downtown Toronto employer come with intense onboarding deliverables and hybrid Bay Street office days under Ontario's probationary period.",
      "choices": {
        "A": {
          "label": "Set Bi-Weekly Manager Alignment & Deliver Predictably",
          "summary": "Clear 90-day probation cleanly with strong standing."
        },
        "B": {
          "label": "Invest in Commute-Ready Winter Office Wardrobe",
          "summary": "Spend modest CAD once to stay sharp on Bay Street."
        },
        "C": {
          "label": "Pull Unsustainable Late Nights Without Asking Help",
          "summary": "Clear probation while spiking early burnout."
        }
      }
    },
    "pg": {
      "title": "90-Day Ontario Probation & Bay Street Hybrid Sprint",
      "description": "First 90 days at downtown Toronto firm bring tight onboarding targets and hybrid Bay Street commute under Ontario probation rules.",
      "choices": {
        "A": {
          "label": "Do Bi-Weekly Manager Sync & Deliver Steady",
          "summary": "Pass 90-day probation cleanly with strong office reputation."
        },
        "B": {
          "label": "Buy Sharp Winter Office Coat & Boots Once",
          "summary": "Spend modest CAD once to handle Bay Street commute comfortably."
        },
        "C": {
          "label": "Burn Late Nights Solo Without Asking Clarity",
          "summary": "Clear probation while pushing early burnout high."
        }
      }
    }
  },
  "de_ber_01_anmeldung_appointment_bottleneck": {
    "en": {
      "title": "Bürgeramt Anmeldung Appointment Backlog & Wohnungsgeberbestätigung",
      "description": "You have 14 days to register your Berlin address, but Bürgeramt slots are booked weeks ahead—or a short-term sublet landlord refuses to sign a Wohnungsgeberbestätigung.",
      "choices": {
        "A": {
          "label": "Refresh Berlin.de Early-Morning Cancellations",
          "summary": "Secure a free same-week slot at any Berlin district Bürgeramt."
        },
        "B": {
          "label": "Switch to Verified Anmeldung-Eligible WG Room",
          "summary": "Pay slightly higher rent for a legal landlord-confirmed address."
        },
        "C": {
          "label": "Stay in Informal Sublet Without Anmeldung",
          "summary": "Delay Steuer-ID and risk temporary Tax Class VI withholding."
        }
      }
    },
    "pg": {
      "title": "Bürgeramt Anmeldung Slot Queue & Landlord Wohnungsgeberbestätigung",
      "description": "You get 14 days to register Berlin address, but Bürgeramt appointments choke for weeks—or temporary sublet landlord refuse to sign Wohnungsgeberbestätigung.",
      "choices": {
        "A": {
          "label": "Refresh Berlin.de Early Morning for Cancellations",
          "summary": "Catch free same-week slot inside any Berlin district Bürgeramt."
        },
        "B": {
          "label": "Move Into Verified WG With Proper Anmeldung",
          "summary": "Pay small extra rent for proper landlord confirmation letter."
        },
        "C": {
          "label": "Remain Inside Informal Sublet Without Anmeldung",
          "summary": "Delay your Steuer-ID and risk landing inside Tax Class VI payroll."
        }
      }
    }
  },
  "de_ber_02_steuerklasse_vi_payroll": {
    "en": {
      "title": "Temporary Steuerklasse VI (Tax Class VI) Before Steuer-ID Arrives",
      "description": "Your Berlin employer runs your first monthly payroll before your 11-digit Steuer-ID arrives by post from BZSt, temporarily placing you in the highest withholding bracket (Tax Class VI).",
      "choices": {
        "A": {
          "label": "Request Steuer-ID Printout at Local Finanzamt",
          "summary": "Speed up submission to HR so next payroll corrects Tax Class I."
        },
        "B": {
          "label": "Bridge Month-1 Rent From Arrival Reserve",
          "summary": "Absorb temporary cut and recover overpayment automatically."
        },
        "C": {
          "label": "Ignore Until Year-End Tax Return",
          "summary": "Wait months to reclaim overpaid tax via annual filing."
        }
      }
    },
    "pg": {
      "title": "Tax Class VI (Steuerklasse VI) Heavy Cut Before Steuer-ID Drop",
      "description": "Your Berlin company run first payroll before your 11-digit Steuer-ID post arrive from BZSt, putting you temporarily inside Germany highest tax bracket (Steuerklasse VI).",
      "choices": {
        "A": {
          "label": "Go Local Finanzamt Collect Steuer-ID Printout",
          "summary": "Give HR sharp-sharp make next month payroll fix to Tax Class I."
        },
        "B": {
          "label": "Cover Month-1 Bills From Arrival Buffer",
          "summary": "Absorb temporary cut now while HR payroll refund excess next cycle."
        },
        "C": {
          "label": "Wait Till Year-End Annual Tax Filing",
          "summary": "Carry lower net pay for months before reclaiming tax refund."
        }
      }
    }
  },
  "de_ber_03_rundfunkbeitrag_letter": {
    "en": {
      "title": "Beitragsservice Rundfunkbeitrag Household Demand Arrives",
      "description": "Shortly after your Anmeldung, ARD ZDF Deutschlandradio Beitragsservice mails a registration letter for the mandatory per-household broadcasting fee.",
      "choices": {
        "A": {
          "label": "Link to Flatmate's Existing Beitragsnummer",
          "summary": "Split the single household fee across your Berlin WG."
        },
        "B": {
          "label": "Register Solo Apartment via SEPA Direct Debit",
          "summary": "Avoid late penalties on a single-occupant flat."
        },
        "C": {
          "label": "Ignore the German Letter",
          "summary": "Accumulate backdated quarterly charges and late fees."
        }
      }
    },
    "pg": {
      "title": "Beitragsservice Rundfunkbeitrag Household Radio/TV Bill Drop",
      "description": "Shortly after Anmeldung, ARD ZDF Deutschlandradio Beitragsservice send letter demanding the mandatory per-apartment broadcasting fee.",
      "choices": {
        "A": {
          "label": "Link With Flatmate's Existing Beitragsnummer",
          "summary": "Split the one household fee across everybody inside your Berlin WG."
        },
        "B": {
          "label": "Register Solo Flat via SEPA Direct Debit",
          "summary": "Pay clean monthly/quarterly to avoid late penalties on solo flat."
        },
        "C": {
          "label": "Ignore the German Envelope",
          "summary": "Allow backdated charges and warning surcharge pile up."
        }
      }
    }
  },
  "de_ber_04_mietkaution_three_instalments": {
    "en": {
      "title": "Berlin 3-Month Kaltmiete Deposit (Mietkaution) Crunch",
      "description": "You land a rare long-term Berlin lease, and the landlord requests 3 months' cold rent as Mietkaution upfront—but German civil law (BGB §551) entitles you to pay in 3 equal monthly instalments.",
      "choices": {
        "A": {
          "label": "Invoke BGB §551 3-Instalment Payment Right",
          "summary": "Spread the deposit across Months 1–3 to protect arrival liquidity."
        },
        "B": {
          "label": "Pay Full Mietkaution Upfront Into Escrow",
          "summary": "Clear deposit obligation immediately if cash buffer is strong."
        },
        "C": {
          "label": "Use Commercial Mietkautionsbürgschaft",
          "summary": "Preserve cash now in exchange for an annual insurance fee."
        }
      }
    },
    "pg": {
      "title": "Berlin 3-Month Kaltmiete Deposit (Mietkaution) Squeeze",
      "description": "You finally see long-term Berlin flat, and landlord ask 3 months cold rent Mietkaution upfront—even though German law BGB §551 allow you pay am in 3 monthly parts.",
      "choices": {
        "A": {
          "label": "Use BGB §551 Right Pay in 3 Monthly Parts",
          "summary": "Spread deposit across Months 1–3 so arrival cash no go finish."
        },
        "B": {
          "label": "Pay Full Mietkaution Once Into Protected Account",
          "summary": "Clear deposit completely upfront if your EUR reserve strong."
        },
        "C": {
          "label": "Use Commercial Deposit Guarantee Insurance",
          "summary": "Keep arrival cash free while paying yearly insurance fee."
        }
      }
    }
  },
  "de_ber_05_gkv_health_insurance_setup": {
    "en": {
      "title": "Mandatory Krankenversicherung (GKV) Backdated Contribution Check",
      "description": "German health insurance is compulsory from Day 1 of residency; gaps between arrival travel insurance and public GKV enrollment can trigger backdated monthly contributions.",
      "choices": {
        "A": {
          "label": "Enroll Immediately in Public GKV (e.g. TK/AOK)",
          "summary": "Ensure seamless coverage for university, employer, and LEA."
        },
        "B": {
          "label": "Verify Employer Payroll Registration",
          "summary": "Confirm HR submitted your Sozialversicherungsnummer and GKV fund."
        },
        "C": {
          "label": "Delay Switching From Travel Insurance",
          "summary": "Risk backdated premium billing and residence permit delay."
        }
      }
    },
    "pg": {
      "title": "Mandatory Krankenversicherung (GKV) Backdated Premium Check",
      "description": "German health cover compulsory from Day 1 of stay; gap between arrival travel insurance and public GKV registration fit trigger backdated contributions.",
      "choices": {
        "A": {
          "label": "Enroll Sharp-Sharp With Public GKV (e.g. TK/AOK)",
          "summary": "Clear university, employer, and LEA Ausländerbehörde checks cleanly."
        },
        "B": {
          "label": "Confirm HR Submitted Your GKV & Social Number",
          "summary": "Verify employer payroll link your health fund without gap."
        },
        "C": {
          "label": "Delay Changing From Travel Insurance",
          "summary": "Risk backdated monthly premium bills and residence permit delay."
        }
      }
    }
  },
  "de_ber_06_nebenkosten_annual_reconciliation": {
    "en": {
      "title": "Annual Nebenkostenabrechnung (Heating & Utility Settlement)",
      "description": "Your Berlin landlord delivers the annual Nebenkostenabrechnung reconciling your monthly Warmmiete prepayments against actual winter heating and water meter usage.",
      "choices": {
        "A": {
          "label": "Audit Statement With Mieterverein & Pay Verified Balance",
          "summary": "Confirm meter readings and legal 12-month billing window before settling."
        },
        "B": {
          "label": "Pay Demand Immediately & Adjust Monthly Prepayment",
          "summary": "Avoid next year's surprise lump sum."
        },
        "C": {
          "label": "Dispute Without Checking Meter Readings",
          "summary": "Risk late-payment friction with landlord."
        }
      }
    },
    "pg": {
      "title": "Annual Nebenkostenabrechnung (Winter Heating & Utility Settlement)",
      "description": "Berlin landlord send yearly Nebenkostenabrechnung comparing your monthly Warmmiete prepayments against real winter heating and water meter bills.",
      "choices": {
        "A": {
          "label": "Check Statement With Mieterverein Before Paying",
          "summary": "Confirm meter numbers and 12-month legal rule before paying balance."
        },
        "B": {
          "label": "Pay Verified Bill & Adjust Monthly Prepayment",
          "summary": "Stop big lump-sum surprise next year."
        },
        "C": {
          "label": "Fight Bill Without Checking Meter Readings",
          "summary": "Create avoidable landlord trouble and reminder fees."
        }
      }
    }
  },
  "de_ber_07_deutschlandticket_subscription": {
    "en": {
      "title": "BVG Deutschlandticket Subscription & Cancellation Deadline",
      "description": "Subscribing to the nationwide Deutschlandticket covers all Berlin U-Bahn, S-Bahn, trams, and regional trains—but it auto-renews monthly unless cancelled by the 10th of the month.",
      "choices": {
        "A": {
          "label": "Activate Deutschlandticket / University Semesterticket",
          "summary": "Cover all Berlin and regional Germany travel on one flat pass."
        },
        "B": {
          "label": "Ask Employer for Jobticket Subsidy",
          "summary": "Lower monthly commute cost via tax-advantaged employer contribution."
        },
        "C": {
          "label": "Buy Single BVG Tickets Without Pass",
          "summary": "Pay more per week if commuting daily."
        }
      }
    },
    "pg": {
      "title": "BVG Deutschlandticket Subscription & 10th-of-Month Cancel Rule",
      "description": "Deutschlandticket cover all Berlin U-Bahn, S-Bahn, trams, and regional German trains—but e dey auto-renew monthly unless you cancel by the 10th.",
      "choices": {
        "A": {
          "label": "Activate Deutschlandticket / Student Semesterticket",
          "summary": "Cover Berlin and whole-Germany regional rail under one flat fare."
        },
        "B": {
          "label": "Ask Company Give You Jobticket Discount",
          "summary": "Cut monthly transport cost further with employer tax-free support."
        },
        "C": {
          "label": "Buy Single BVG Tickets Every Day",
          "summary": "Spend plenty more per week if you dey move daily."
        }
      }
    }
  },
  "de_ber_08_german_language_job_barrier": {
    "en": {
      "title": "B1/B2 German Requirement Limits Non-Tech Job Pool",
      "description": "While Berlin's tech startups hire in English, many mid-sized employers, healthcare roles, and official offices require B1/B2 German—slowing job conversion without language investment.",
      "choices": {
        "A": {
          "label": "Enroll in Subsidized VHS Evening German Course",
          "summary": "Build B1/B2 credentials affordably while job hunting."
        },
        "B": {
          "label": "Focus Strictly on English-Speaking Berlin Startups",
          "summary": "Save course fees while competing in a narrower hiring pool."
        },
        "C": {
          "label": "Pay for Intensive Private Language School",
          "summary": "Accelerate fluency at higher upfront EUR cost."
        }
      }
    },
    "pg": {
      "title": "B1/B2 German Language Requirement Shrink Non-Tech Job Pool",
      "description": "Tech startups for Berlin dey hire in English, but plenty German companies, clinics, and offices ask B1/B2 German before dem move forward.",
      "choices": {
        "A": {
          "label": "Join Subsidized VHS Evening German Class",
          "summary": "Build B1/B2 certificate affordably while searching for roles."
        },
        "B": {
          "label": "Target English-First Berlin Startups Strictly",
          "summary": "Save tuition money, though competition inside English pool tight."
        },
        "C": {
          "label": "Pay Intensive Private German School",
          "summary": "Learn faster at steeper upfront EUR cost."
        }
      }
    }
  },
  "de_ber_09_student_140_full_days_rule": {
    "en": {
      "title": "German Student 140 Full-Day / Werkstudent Work Rules",
      "description": "Non-EU students in Berlin can work up to 140 full days (or 280 half days / 20 hours/week during lecture periods) per year—and must track days carefully to protect residence renewal.",
      "choices": {
        "A": {
          "label": "Target a 20-Hr/Week Werkstudent Role",
          "summary": "Gain career-relevant Berlin experience with favourable social-security status."
        },
        "B": {
          "label": "Take Minijob Alongside Full Course Load",
          "summary": "Keep work hours light to protect exam grades and visa renewal."
        },
        "C": {
          "label": "Rely Only on Sperrkonto Monthly Payout",
          "summary": "Avoid work fatigue while living strictly on blocked-account releases."
        }
      }
    },
    "pg": {
      "title": "German Student 140 Full-Day / Werkstudent Legal Limit",
      "description": "Non-EU students inside Berlin fit work 140 full days (or 280 half days / 20 hrs/wk in lecture weeks) each year—track days well to protect permit renewal.",
      "choices": {
        "A": {
          "label": "Target 20-Hr/Week Werkstudent Role",
          "summary": "Build real German career CV with lower student social deductions."
        },
        "B": {
          "label": "Do Light Minijob Alongside Heavy Lectures",
          "summary": "Keep school grades strong and stay well inside visa rules."
        },
        "C": {
          "label": "Live Strictly on Sperrkonto Monthly Release",
          "summary": "Avoid shift fatigue while managing blocked-account payout tightly."
        }
      }
    }
  },
  "de_ber_10_sperrkonto_monthly_release_timing": {
    "en": {
      "title": "Blocked Account (Sperrkonto) Activation & First Payout Lag",
      "description": "Unlocking your German blocked account monthly payout requires completing passport verification and linking a German IBAN, creating a 2–3 week arrival cash bridge.",
      "choices": {
        "A": {
          "label": "Open SEPA IBAN Digital Account on Day 1",
          "summary": "Trigger first Sperrkonto disbursement within days of arrival."
        },
        "B": {
          "label": "Carry Dedicated Arrival Buffer Cash/Card",
          "summary": "Cover first 3 weeks of groceries and BVG fares without panic."
        },
        "C": {
          "label": "Wait for Traditional Branch IBAN",
          "summary": "Endure 3+ week payout delay while borrowing from peers."
        }
      }
    },
    "pg": {
      "title": "Blocked Account (Sperrkonto) Activation & First Payout Delay",
      "description": "Releasing your Sperrkonto monthly payout need passport check plus active German IBAN, leaving 2–3 weeks arrival cash gap.",
      "choices": {
        "A": {
          "label": "Open Digital SEPA IBAN Account on Day 1",
          "summary": "Receive first Sperrkonto payout inside few days after landing."
        },
        "B": {
          "label": "Carry Separate 3-Week Arrival Buffer Cash/Card",
          "summary": "Pay groceries and BVG pass smoothly without panicking."
        },
        "C": {
          "label": "Wait for Traditional Branch Paper IBAN",
          "summary": "Endure 3+ weeks payout delay and tight cash pressure."
        }
      }
    }
  },
  "de_ber_11_diaspora_remittance_eur_ngn": {
    "en": {
      "title": "Urgent Family Support Request Back in Nigeria",
      "description": "Family in Nigeria face rising living costs and ask for EUR transfers during the same month your Berlin rent and health insurance debit via SEPA.",
      "choices": {
        "A": {
          "label": "Send Full Requested Amount",
          "summary": "Support home immediately while tightening Berlin grocery budget."
        },
        "B": {
          "label": "Send Capped Monthly Remittance",
          "summary": "Protect SEPA rent/GKV standing orders first."
        },
        "C": {
          "label": "Explain Berlin Tax & Rent Reality Honestly",
          "summary": "Postpone transfer until next payday."
        }
      }
    },
    "pg": {
      "title": "Urgent Naija Family Support Meet Berlin SEPA Standing Orders",
      "description": "Relatives back for Nigeria ask for Euro transfer inside same week your Berlin Warmmiete and GKV health contribution debit via SEPA.",
      "choices": {
        "A": {
          "label": "Send Everything Dem Ask",
          "summary": "Solve home need sharp-sharp while squeezing Berlin grocery spend."
        },
        "B": {
          "label": "Protect SEPA Rent First & Send Capped Support",
          "summary": "Make sure landlord and GKV standing orders never bounce."
        },
        "C": {
          "label": "Explain Berlin Tax & Rent Reality Clearly",
          "summary": "Shift transfer date until next salary drop."
        }
      }
    }
  },
  "de_ber_12_berlin_bureaucracy_and_winter_blues": {
    "en": {
      "title": "German Paper Mail Overload & Grey Berlin Winter Fatigue",
      "description": "Dense German-language letters from Finanzamt, insurance, and landlord pile up during dark winter weeks, creating administrative overwhelm.",
      "choices": {
        "A": {
          "label": "Visit Berlin Welcome Center & Translate Promptly",
          "summary": "Stay ahead of statutory German letter deadlines."
        },
        "B": {
          "label": "Join Nigerian-German Community Meetup",
          "summary": "Share practical Berlin tips and rebuild social energy."
        },
        "C": {
          "label": "Leave Unopened Letters Stacked on Desk",
          "summary": "Miss response deadlines and risk avoidable reminder fees."
        }
      }
    },
    "pg": {
      "title": "German Paper Mail Pile-Up & Grey Berlin Winter Stress",
      "description": "Long German official letters from Finanzamt, insurance, and landlord stack up under grey skies, bringing heavy administrative pressure.",
      "choices": {
        "A": {
          "label": "Visit Berlin Welcome Center & Translate Early",
          "summary": "Reply every official German letter before deadline fees show."
        },
        "B": {
          "label": "Attend Nigerian-German Community Meetup",
          "summary": "Share practical survival tips and recharge with peers."
        },
        "C": {
          "label": "Leave Unopened Letters on Table",
          "summary": "Miss reply deadlines and attract avoidable penalty charges."
        }
      }
    }
  },
  "de_ber_13_finanzamt_tax_refund": {
    "en": {
      "title": "German Annual Income Tax Refund (Steuererklärung) via ELSTER",
      "description": "Filing your German tax return for a partial arrival year—claiming relocation expenses (Umzugskosten) and prior Tax Class VI overpayment—triggers a substantial Finanzamt refund.",
      "choices": {
        "A": {
          "label": "File via ELSTER / Tax App & Bank Full Refund",
          "summary": "Reclaim overpaid tax and bolster emergency buffer."
        },
        "B": {
          "label": "Hire Lohnsteuerhilfeverein for Complex Return",
          "summary": "Pay modest membership fee to maximize legal deductions."
        },
        "C": {
          "label": "Use Refund to Clear Remaining Mietkaution Instalments",
          "summary": "Eliminate recurring deposit outflow."
        }
      }
    },
    "pg": {
      "title": "Finanzamt Tax Refund (Steuererklärung) Enter Account via ELSTER",
      "description": "Filing your partial-year German tax return—claiming relocation Umzugskosten and Tax Class VI overpayment—trigger solid Finanzamt refund.",
      "choices": {
        "A": {
          "label": "File via ELSTER & Save Full Refund",
          "summary": "Collect overpaid tax straight into emergency reserve."
        },
        "B": {
          "label": "Use Lohnsteuerhilfeverein Tax Help Association",
          "summary": "Pay small annual fee make expert claim all legal deductions."
        },
        "C": {
          "label": "Clear Remaining Mietkaution Parts With Refund",
          "summary": "Remove monthly deposit payment stress early."
        }
      }
    }
  },
  "de_ber_14_eu_blue_card_salary_step_up": {
    "en": {
      "title": "Probation Completion (Probezeit) & EU Blue Card Stability",
      "description": "You pass your 6-month German Probezeit with strong reviews, unlocking job security, a modest pay review, and clearer eligibility for an EU Blue Card / permanent residency track.",
      "choices": {
        "A": {
          "label": "Keep Lean Berlin Flat & Build 3-Month Cushion",
          "summary": "Lock in long-term financial security."
        },
        "B": {
          "label": "Negotiate Employer Deutschlandticket Subsidy",
          "summary": "Add tax-free monthly transit savings."
        },
        "C": {
          "label": "Begin B1 German Certification for Faster PR",
          "summary": "Accelerate German Niederlassungserlaubnis timeline."
        }
      }
    },
    "pg": {
      "title": "Cleared 6-Month Probezeit & EU Blue Card Career Stability",
      "description": "You pass Germany's 6-month Probezeit probation cleanly, unlocking permanent job security, salary uplift, and faster EU Blue Card / PR path.",
      "choices": {
        "A": {
          "label": "Keep Lean WG/Flat & Build 3-Month Cushion",
          "summary": "Lock solid long-term financial safety."
        },
        "B": {
          "label": "Negotiate Employer Deutschlandticket Jobticket",
          "summary": "Save tax-free money on Berlin monthly transport."
        },
        "C": {
          "label": "Target B1 German Exam for Faster Niederlassungserlaubnis",
          "summary": "Shorten permanent residency timeline cleanly."
        }
      }
    }
  },
  "de_ber_15_daad_or_deutschlandstipendium": {
    "en": {
      "title": "Deutschlandstipendium or Paid HiWi Research Assistantship",
      "description": "Strong academic standing at a Berlin public university opens eligibility for the €300/month Deutschlandstipendium or a paid student assistant (HiWi) contract.",
      "choices": {
        "A": {
          "label": "Apply for Deutschlandstipendium",
          "summary": "Secure €300/month merit grant without adding work hours."
        },
        "B": {
          "label": "Take Departmental HiWi Contract",
          "summary": "Earn steady monthly pay plus academic mentorship."
        },
        "C": {
          "label": "Channel Award Directly Into Emergency Buffer",
          "summary": "Protect against winter Nebenkosten surprises."
        }
      }
    },
    "pg": {
      "title": "€300/Month Deutschlandstipendium or Paid HiWi Research Role",
      "description": "Strong grades at your Berlin university qualify you for €300/month Deutschlandstipendium merit grant or paid department HiWi assistant role.",
      "choices": {
        "A": {
          "label": "Apply for Deutschlandstipendium Grant",
          "summary": "Get €300/month support without cutting into lecture time."
        },
        "B": {
          "label": "Accept Departmental HiWi Student Contract",
          "summary": "Earn clean monthly salary plus professor recommendation."
        },
        "C": {
          "label": "Save Full Award Into Winter Nebenkosten Buffer",
          "summary": "Protect against end-of-year heating settlement bills."
        }
      }
    }
  },
  "de_ber_16_semesterbeitrag_re_enrolment": {
    "en": {
      "title": "Berlin University Semesterbeitrag (Re-Enrolment) Deadline",
      "description": "Even though Berlin public universities charge zero tuition, your mandatory Semesterbeitrag (student union + Semesterticket fee) is due—missing it triggers automatic exmatriculation.",
      "choices": {
        "A": {
          "label": "Transfer Semesterbeitrag Immediately via SEPA",
          "summary": "Lock re-enrolment and nationwide student transit pass cleanly."
        },
        "B": {
          "label": "Apply for Student Hardship Fee Deferral Office",
          "summary": "Buy extra weeks with university social office paperwork."
        },
        "C": {
          "label": "Miss Re-Enrolment Window & Pay Late Admin Fine",
          "summary": "Risk student-status freeze and avoidable late penalty."
        }
      }
    },
    "pg": {
      "title": "Berlin University Semesterbeitrag (Re-Enrolment) Payment Due",
      "description": "Even though Berlin public university no charge tuition, compulsory Semesterbeitrag (union + Semesterticket fee) due—missing am mean exmatriculation.",
      "choices": {
        "A": {
          "label": "Send Semesterbeitrag Sharp-Sharp via SEPA",
          "summary": "Lock next term registration and nationwide student transit pass."
        },
        "B": {
          "label": "Ask University Social Office for Short Extension",
          "summary": "Get extra weeks with student hardship paperwork."
        },
        "C": {
          "label": "Miss Re-Enrolment Window & Pay Late Fine",
          "summary": "Risk student-status block and extra admin surcharge."
        }
      }
    }
  },
  "de_ber_17_german_exam_period_vs_werkstudent": {
    "en": {
      "title": "German Prüfungsphase (Exam Block) vs. Werkstudent Hours",
      "description": "Intense written exams (Klausuren) hit at your Berlin university, forcing you to cut back Werkstudent shifts to protect ECTS credit progress required for LEA permit renewal.",
      "choices": {
        "A": {
          "label": "Request Exam-Week Reduced Werkstudent Roster",
          "summary": "Protect exam pass rate and stay within German study rules."
        },
        "B": {
          "label": "Join University Study Group & Keep Half Shifts",
          "summary": "Balance grades and modest EUR income."
        },
        "C": {
          "label": "Work Max 20 Hours Through Exam Week",
          "summary": "Risk failing core Klausuren and delaying graduation."
        }
      }
    },
    "pg": {
      "title": "German Prüfungsphase Exam Block vs. Werkstudent Shift Hours",
      "description": "Heavy written exams (Klausuren) hit your Berlin school, forcing you trim Werkstudent hours so ECTS credits stay healthy for LEA permit renewal.",
      "choices": {
        "A": {
          "label": "Request Lighter Exam-Week Werkstudent Schedule",
          "summary": "Guard exam pass rate and stay clean on German study rules."
        },
        "B": {
          "label": "Join Campus Study Group & Keep Half Shifts",
          "summary": "Balance grades and steady small Euro pay."
        },
        "C": {
          "label": "Push Full 20 Hours Straight Through Exam Week",
          "summary": "Risk failing core Klausuren and stretching degree."
        }
      }
    }
  },
  "de_ber_18_chancenkarte_jobseeker_clock": {
    "en": {
      "title": "Chancenkarte / Job-Seeker Permit Clock & Anabin Degree Check",
      "description": "Your Berlin job-seeker runway is ticking while a German HR team asks for formal ZAB / Anabin recognition of your Nigerian degree before issuing a full-time contract.",
      "choices": {
        "A": {
          "label": "Print Free Anabin Match or File ZAB Evaluation Immediately",
          "summary": "Remove HR degree-recognition friction for Berlin employers."
        },
        "B": {
          "label": "Target Berlin Startups Accepting Direct English Portfolios",
          "summary": "Keep zero-fee momentum while ZAB processes."
        },
        "C": {
          "label": "Delay Degree Recognition Until Final Offer",
          "summary": "Risk losing a contract waiting weeks for ZAB paperwork."
        }
      }
    },
    "pg": {
      "title": "Chancenkarte / Job-Seeker Clock & Anabin Degree Check",
      "description": "Berlin job-seeker months dey run while German HR ask formal ZAB / Anabin recognition of your Naija university degree before signing contract.",
      "choices": {
        "A": {
          "label": "Print Free Anabin Match or Pay €208 ZAB Check Now",
          "summary": "Clear German HR degree barrier sharp-sharp."
        },
        "B": {
          "label": "Target English Berlin Startups Accepting Portfolios",
          "summary": "Keep zero-fee job momentum while ZAB dey process."
        },
        "C": {
          "label": "Wait Till Final Offer Before Checking Anabin",
          "summary": "Risk losing offer waiting weeks for ZAB certificate."
        }
      }
    }
  },
  "de_ber_19_minijob_538_cap_juggle": {
    "en": {
      "title": "Surviving on Berlin Minijob Earnings + Voluntary GKV Premium",
      "description": "While hunting for a full-time Berlin role, your part-time Minijob covers groceries and transit—but paying voluntary public health insurance out of pocket keeps cash margins razor-thin.",
      "choices": {
        "A": {
          "label": "Upgrade to Midi-Job (Sozialversicherungspflichtig) Role",
          "summary": "Unlock employer-split GKV health insurance while job hunting."
        },
        "B": {
          "label": "Keep Lean WG Budget & Bridge From Arrival Reserve",
          "summary": "Preserve interview focus without burning out."
        },
        "C": {
          "label": "Ignore GKV Monthly Direct Debit Notice",
          "summary": "Accumulate health-fund arrears and late reminders."
        }
      }
    },
    "pg": {
      "title": "Managing Berlin Minijob Pay + Voluntary GKV Health Insurance",
      "description": "While hunting full-time Berlin job, Minijob pay cover food and BVG—but paying voluntary GKV health insurance yourself keep cash margin very tight.",
      "choices": {
        "A": {
          "label": "Move to Midi-Job Role With Employer Health Split",
          "summary": "Unlock company-shared GKV health cover while interviewing."
        },
        "B": {
          "label": "Keep Lean WG Spending & Bridge From Arrival Cash",
          "summary": "Protect full-time interview focus cleanly."
        },
        "C": {
          "label": "Ignore Monthly GKV SEPA Notice",
          "summary": "Pile up health-insurance arrears and reminder charges."
        }
      }
    }
  },
  "de_ber_20_blue_card_employer_change_lea": {
    "en": {
      "title": "Year-1 EU Blue Card Employer-Change Notification to LEA",
      "description": "A rival Berlin tech firm offers a stronger salary in Month 8—but changing employers during your first 12 months on an EU Blue Card requires formal notification to Berlin's LEA Ausländerbehörde.",
      "choices": {
        "A": {
          "label": "Notify Berlin LEA Properly & Negotiate Internal Match First",
          "summary": "Secure higher net pay cleanly without permit disruption."
        },
        "B": {
          "label": "Accept External Offer & File LEA Notification Online",
          "summary": "Step up salary while waiting for 30-day LEA review window."
        },
        "C": {
          "label": "Stay Put Without Leveraging the Market Benchmark",
          "summary": "Keep zero admin friction while leaving salary growth on the table."
        }
      }
    },
    "pg": {
      "title": "Year-1 EU Blue Card Job Switch Notice to Berlin LEA",
      "description": "Another Berlin tech firm offer better salary in Month 8—changing company inside first 12 months on EU Blue Card require formal LEA Ausländerbehörde notice.",
      "choices": {
        "A": {
          "label": "File LEA Notice Cleanly & Ask Current Firm Match",
          "summary": "Secure stronger monthly Euro pay with zero permit drama."
        },
        "B": {
          "label": "Take New Offer & Submit LEA Change Online",
          "summary": "Jump salary smoothly while waiting 30-day LEA review."
        },
        "C": {
          "label": "Stay Quiet Without Using Your Market Value",
          "summary": "Zero admin stress, though you leave extra salary behind."
        }
      }
    }
  },
  "de_ber_21_german_probezeit_relocation_tax": {
    "en": {
      "title": "Navigating 6-Month Probezeit & Saving Umzugskosten Tax Receipts",
      "description": "Your Berlin employment contract carries a standard 6-month Probezeit (2-week notice period). Meanwhile, keeping flights, deposit, and work-setup receipts can unlock German tax deductions.",
      "choices": {
        "A": {
          "label": "Archive All Flight/Setup Receipts & Lock 90-Day Manager Goals",
          "summary": "Protect probation and maximize next year's Finanzamt refund."
        },
        "B": {
          "label": "Join German Tech/Worker Union & Legal Insurance (Rechtsschutz)",
          "summary": "Add modest monthly peace of mind for workplace/tenancy rights."
        },
        "C": {
          "label": "Discard Arrival Receipts & Wing Probation Reviews",
          "summary": "Miss legitimate tax deductions and increase probation anxiety."
        }
      }
    },
    "pg": {
      "title": "6-Month German Probezeit & Keeping Umzugskosten Tax Receipts",
      "description": "Your Berlin job carry 6-month Probezeit (2-week notice rule), and saving flight, deposit, and work-setup receipts unlock solid German tax refund.",
      "choices": {
        "A": {
          "label": "Save Every Arrival Receipt & Lock 90-Day Goals",
          "summary": "Pass Probezeit cleanly and boost next year Finanzamt refund."
        },
        "B": {
          "label": "Get Legal Protection Insurance (Rechtsschutz)",
          "summary": "Pay small amount for solid workplace and tenant backing."
        },
        "C": {
          "label": "Throw Receipts Away & Wing Probation Check-Ins",
          "summary": "Lose legal tax deductions and carry extra probation worry."
        }
      }
    }
  },
  "us_hou_01_ssn_and_credit_deposit_wall": {
    "en": {
      "title": "No US Credit Score Triggers Higher Houston Apartment Deposit",
      "description": "With no US FICO credit file or SSN history yet, a Houston apartment complex asks for a higher refundable security deposit or a third-party lease guarantor.",
      "choices": {
        "A": {
          "label": "Present Employer Offer / I-20 & Negotiate Standard Deposit",
          "summary": "Provide income verification and bank statements to lower deposit demand."
        },
        "B": {
          "label": "Start in Furnished Roomshare Near Medical Center/Alief",
          "summary": "Avoid heavy solo lease deposits while building US credit score."
        },
        "C": {
          "label": "Pay Non-Refundable Surety Bond Fee",
          "summary": "Reduce upfront cash outlay while forfeiting deposit refund."
        }
      }
    },
    "pg": {
      "title": "Zero US Credit Score Make Houston Apartment Ask Bigger Deposit",
      "description": "Without US FICO credit score or SSN record yet, Houston apartment leasing office ask bigger refundable deposit or third-party guarantor.",
      "choices": {
        "A": {
          "label": "Show Offer Letter / I-20 & Negotiate Standard Deposit",
          "summary": "Use income proof and bank statements to drop extra deposit demand."
        },
        "B": {
          "label": "Start With Furnished Room Near Med Center / Alief",
          "summary": "Skip heavy solo lease deposit while building US credit score."
        },
        "C": {
          "label": "Buy Non-Refundable Surety Bond Fee",
          "summary": "Pay small upfront today, though you no go get deposit refund later."
        }
      }
    }
  },
  "us_hou_02_texas_car_and_auto_insurance": {
    "en": {
      "title": "Houston Car Dependency, Texas Driver License & New-Driver Auto Insurance",
      "description": "Outside core METRORail corridors, Houston's vast highway layout makes daily commuting difficult without a car—and Texas drivers with no prior US insurance history face elevated initial auto premiums.",
      "choices": {
        "A": {
          "label": "Live Near METRORail / Bus Line First 6 Months",
          "summary": "Use METRO Q Fare Card and defer car ownership until income stabilizes."
        },
        "B": {
          "label": "Obtain Texas DPS License & Reliable Used Car",
          "summary": "Unlock wider Houston job reach while absorbing insurance and fuel."
        },
        "C": {
          "label": "Rely Daily on Rideshares Across Houston",
          "summary": "Skip car upfront cost but incur steep monthly rideshare spend."
        }
      }
    },
    "pg": {
      "title": "Houston Motor Dependency, Texas Driver Licence & New-Driver Insurance",
      "description": "Outside METRORail corridor, Houston wide highways hard without car—and drivers with zero prior US insurance history face steep initial Texas auto premiums.",
      "choices": {
        "A": {
          "label": "Stay Near METRORail / Bus First 6 Months",
          "summary": "Use METRO Q Card and wait until salary settle before buying car."
        },
        "B": {
          "label": "Get Texas DPS Licence & Reliable Used Car",
          "summary": "Reach wider Houston jobs while carrying monthly insurance and fuel."
        },
        "C": {
          "label": "Use Uber/Lyft Everywhere Across Houston",
          "summary": "Avoid car purchase upfront, but daily rideshares go chop USD fast."
        }
      }
    }
  },
  "us_hou_03_health_insurance_deductible_bill": {
    "en": {
      "title": "US Health Insurance Deductible Shock After Urgent Care Visit",
      "description": "Even with active employer or university health insurance, an unexpected urgent-care visit and lab tests in Houston leave you with an out-of-pocket bill until your annual deductible is met.",
      "choices": {
        "A": {
          "label": "Verify In-Network Billing & Request Itemized Bill",
          "summary": "Check EOB for coding errors and set up a 0% provider payment plan."
        },
        "B": {
          "label": "Pay Directly From HSA / Emergency Fund",
          "summary": "Settle the deductible cleanly without interest."
        },
        "C": {
          "label": "Ignore Medical Invoice Until Collections",
          "summary": "Preserve cash today but damage US credit score."
        }
      }
    },
    "pg": {
      "title": "US Health Insurance Deductible Shock After Urgent Care Clinic",
      "description": "Even with active school or employer health insurance, urgent-care visit and lab tests in Houston leave you with deductible bill before full insurer cover kick in.",
      "choices": {
        "A": {
          "label": "Verify In-Network Billing & Ask 0% Payment Plan",
          "summary": "Check EOB coding mistakes and split verified bill interest-free."
        },
        "B": {
          "label": "Clear Deductible From HSA or Emergency Reserve",
          "summary": "Settle hospital invoice cleanly without affecting credit record."
        },
        "C": {
          "label": "Ignore Medical Bill Until Collections Call",
          "summary": "Hold cash today, but damage your US credit file badly."
        }
      }
    }
  },
  "us_hou_04_ercot_summer_ac_and_hurricane_prep": {
    "en": {
      "title": "Houston Summer Heatwave AC Bill & Gulf Hurricane Season Prep",
      "description": "Triple-digit Gulf Coast humidity forces near-continuous air conditioning on Texas's deregulated retail electricity market while Atlantic hurricane season requires emergency supplies.",
      "choices": {
        "A": {
          "label": "Lock Fixed-Rate Electricity Plan on Power to Choose",
          "summary": "Avoid variable summer rate spikes and prep basic storm supplies."
        },
        "B": {
          "label": "Raise Thermostat & Run Fans During Peak Afternoon",
          "summary": "Moderate monthly kWh usage while staying safe."
        },
        "C": {
          "label": "Stay on Month-to-Month Variable Rate",
          "summary": "Risk sharp summer electricity bill surges."
        }
      }
    },
    "pg": {
      "title": "Houston Heatwave AC Light Bill & Gulf Hurricane Prep",
      "description": "Heavy Gulf Coast humidity force 24/7 air conditioning on Texas retail power market while Atlantic hurricane prep call for emergency supplies.",
      "choices": {
        "A": {
          "label": "Lock Fixed-Rate Plan on Power to Choose & Prep Kit",
          "summary": "Escape variable summer rate spikes and store storm essentials."
        },
        "B": {
          "label": "Raise Thermostat & Run Ceiling Fans Afternoon",
          "summary": "Trim monthly kWh usage while staying cool safely."
        },
        "C": {
          "label": "Stay on Month-to-Month Variable Power Plan",
          "summary": "Expose yourself to wild summer ERCOT electricity spikes."
        }
      }
    }
  },
  "us_hou_05_fica_withholding_check_for_f1": {
    "en": {
      "title": "FICA Payroll Tax Check for Nonresident F-1 Students",
      "description": "You review your first Houston campus or OPT paycheck and notice 7.65% FICA (Social Security + Medicare) withheld—even though nonresident F-1 students in their first 5 calendar years are generally FICA-exempt.",
      "choices": {
        "A": {
          "label": "Notify HR Payroll & Request FICA Refund",
          "summary": "Provide I-20/visa proof so employer stops withholding and refunds FICA."
        },
        "B": {
          "label": "File IRS Form 843 If Employer Cannot Refund",
          "summary": "Reclaim over-withheld FICA directly from the IRS."
        },
        "C": {
          "label": "Leave Deduction Unchecked",
          "summary": "Forfeit 7.65% of eligible student wages unnecessarily."
        }
      }
    },
    "pg": {
      "title": "7.65% FICA Payroll Tax Mistakenly Cut From F-1 Student Pay",
      "description": "You check your Houston campus or OPT payslip and see 7.65% FICA (Social Security + Medicare) deducted—even though nonresident F-1 students inside first 5 years normally exempt.",
      "choices": {
        "A": {
          "label": "Alert HR Payroll With I-20 & Request FICA Refund",
          "summary": "Make employer stop deduction and return over-withheld FICA tax."
        },
        "B": {
          "label": "File IRS Form 843 If Employer No Fit Refund",
          "summary": "Reclaim FICA tax directly from the IRS."
        },
        "C": {
          "label": "Leave the Wrong Deduction Alone",
          "summary": "Dash away 7.65% of legal student pay unnecessarily."
        }
      }
    }
  },
  "us_hou_06_ssn_eligibility_and_work_auth": {
    "en": {
      "title": "SSA Social Security Number Processing Delay on Arrival",
      "description": "Booking an SSA appointment in Houston and waiting for your physical SSN card slows initial credit-card applications and some HR onboarding portals.",
      "choices": {
        "A": {
          "label": "Apply at Houston SSA Office With I-94 & Work Permit",
          "summary": "Obtain receipt letter so HR can onboard you while card mails."
        },
        "B": {
          "label": "Confirm Employer Can Run Temporary Payroll ID",
          "summary": "Avoid first-paycheck delay under IRS rules while SSN is pending."
        },
        "C": {
          "label": "Postpone SSA Visit Until Month 2",
          "summary": "Delay credit history, banking, and tax-form completion."
        }
      }
    },
    "pg": {
      "title": "SSA Social Security Number Queue & Arrival Onboarding Lag",
      "description": "Waiting for Houston SSA appointment and physical SSN card slow down starter credit-card applications and some HR payroll systems.",
      "choices": {
        "A": {
          "label": "Apply at Houston SSA Office With I-94 & Permit",
          "summary": "Collect SSA receipt letter make HR start onboarding while card dey come."
        },
        "B": {
          "label": "Confirm Employer Can Use Temporary Payroll ID",
          "summary": "Ensure first USD paycheck no delay under IRS guidance."
        },
        "C": {
          "label": "Push SSA Visit Till Month 2",
          "summary": "Slow down bank setup, tax forms, and US credit building."
        }
      }
    }
  },
  "us_hou_07_irs_form_8843_and_1040nr": {
    "en": {
      "title": "April 15 IRS Nonresident Tax Filing (Form 1040-NR / Form 8843)",
      "description": "US tax season arrives and you learn that standard resident tax software does not handle nonresident Form 1040-NR—and even non-working F-1 students must submit Form 8843.",
      "choices": {
        "A": {
          "label": "Use University Nonresident Tax Software / VITA Clinic",
          "summary": "File accurate Form 1040-NR / 8843 at low or zero cost."
        },
        "B": {
          "label": "Hire Tax Preparer Familiar With Nonresident Rules",
          "summary": "Pay a filing fee for peace of mind and accurate treaty/deduction handling."
        },
        "C": {
          "label": "Use Resident Tax Software by Mistake",
          "summary": "Risk incorrect filing and future IRS amendment headaches."
        }
      }
    },
    "pg": {
      "title": "April 15 IRS Nonresident Tax Season (Form 1040-NR / Form 8843)",
      "description": "US tax filing reach and normal resident tax apps no support Form 1040-NR—and even F-1 students with zero income must submit IRS Form 8843.",
      "choices": {
        "A": {
          "label": "Use School Nonresident Tax Software / VITA Clinic",
          "summary": "File clean Form 1040-NR and 8843 at low or zero cost."
        },
        "B": {
          "label": "Hire CPA / Tax Preparer Who Know Nonresident Rules",
          "summary": "Pay filing fee for accuracy and proper tax-treaty deductions."
        },
        "C": {
          "label": "Use Resident TurboTax App by Mistake",
          "summary": "Create wrong tax filing and future IRS amendment wahala."
        }
      }
    }
  },
  "us_hou_08_houston_sales_tax_and_tipping": {
    "en": {
      "title": "8.25% Houston Sales Tax & Service Tipping Reality",
      "description": "Texas charges zero state income tax, but Houston's 8.25% combined sales tax and 15–20% dining/service tipping expectations quietly expand monthly living expenses.",
      "choices": {
        "A": {
          "label": "Cook Weekly With HEB & Southwest Houston African Markets",
          "summary": "Take advantage of tax-exempt grocery staples and bulk Nigerian ingredients."
        },
        "B": {
          "label": "Budget 8.25% Tax + Tip Into Monthly Dining Cap",
          "summary": "Prevent surprise end-of-month card balances."
        },
        "C": {
          "label": "Order Delivery Apps Frequently",
          "summary": "Stack taxes, delivery fees, and tips onto monthly burn."
        }
      }
    },
    "pg": {
      "title": "8.25% Houston Sales Tax & 15–20% Service Tipping Pressure",
      "description": "Texas charge 0% state income tax, but Houston 8.25% sales tax plus 15–20% tipping culture quietly swell monthly restaurant and retail bills.",
      "choices": {
        "A": {
          "label": "Cook Bulk With HEB & Southwest Houston Naija Markets",
          "summary": "Save heavily using tax-exempt groceries and Bissonnet/Alief food stores."
        },
        "B": {
          "label": "Add 8.25% Tax + Tip Into Fixed Eating-Out Cap",
          "summary": "Stop end-of-month card bill surprise."
        },
        "C": {
          "label": "Order DoorDash & Uber Eats Often",
          "summary": "Stack delivery fees, sales tax, and tips onto monthly spending."
        }
      }
    }
  },
  "us_hou_09_f1_opt_work_authorization_window": {
    "en": {
      "title": "F-1 CPT/OPT Authorization Timing & Unemployment Day Clock",
      "description": "Transitioning from study to US employment requires timely USCIS OPT EAD approval—and post-completion OPT strictly limits total unemployment days.",
      "choices": {
        "A": {
          "label": "File Form I-765 Early Within 90-Day Window",
          "summary": "Avoid paying Premium Processing while minimizing start-date gaps."
        },
        "B": {
          "label": "Pay USCIS Premium Processing If Offer Start Looms",
          "summary": "Protect high-value job start date at steeper upfront USD fee."
        },
        "C": {
          "label": "Apply Late Near Graduation",
          "summary": "Risk delayed EAD card and lost months of salary."
        }
      }
    },
    "pg": {
      "title": "F-1 CPT/OPT EAD Approval Timing & Unemployment Day Clock",
      "description": "Moving from school into full-time US work depend on fast USCIS OPT EAD approval—and post-completion OPT strictly count total unemployment days.",
      "choices": {
        "A": {
          "label": "Submit Form I-765 Early Inside 90-Day Window",
          "summary": "Save Premium Processing money while avoiding job start gap."
        },
        "B": {
          "label": "Pay USCIS Premium Processing If Job Date Close",
          "summary": "Spend extra USD upfront to protect big salaried offer start date."
        },
        "C": {
          "label": "Wait Till Last Minute Near Graduation",
          "summary": "Risk late EAD card and losing months of salary."
        }
      }
    }
  },
  "us_hou_10_h1b_or_employer_sponsorship_hurdle": {
    "en": {
      "title": "Work Sponsorship Screening in Houston Energy, Healthcare & Tech Hiring",
      "description": "Several mid-sized Houston employers decline applicants needing visa sponsorship, concentrating your job search on larger Texas Medical Center, energy, and tech sponsors.",
      "choices": {
        "A": {
          "label": "Target Verified H-1B / Cap-Exempt Houston Employers",
          "summary": "Focus applications on Texas Medical Center universities, hospitals, and known sponsors."
        },
        "B": {
          "label": "Leverage Houston Nigerian Professional Networks",
          "summary": "Use diaspora referrals in energy, nursing, and software."
        },
        "C": {
          "label": "Mass-Apply Without Filtering Sponsorship History",
          "summary": "Burn energy on dead-end automated rejections."
        }
      }
    },
    "pg": {
      "title": "Visa Sponsorship Screening Inside Houston Hiring",
      "description": "Many mid-sized Houston firms decline candidates needing visa sponsorship, concentrating search on big Texas Medical Center, energy, and tech sponsors.",
      "choices": {
        "A": {
          "label": "Focus on Verified H-1B & Cap-Exempt TMC Employers",
          "summary": "Target hospitals, universities, and big sponsors around Houston."
        },
        "B": {
          "label": "Tap Houston Nigerian Energy & Healthcare Networks",
          "summary": "Use warm community referrals inside nursing, oil/gas, and software."
        },
        "C": {
          "label": "Send Blind Applications Without Filtering Sponsors",
          "summary": "Waste energy on automated rejections."
        }
      }
    }
  },
  "us_hou_11_diaspora_remittance_usd_ngn": {
    "en": {
      "title": "Lagos Family Request While Building Houston Emergency Fund",
      "description": "Relatives back home assume earning in US dollars means instant surplus, requesting urgent support right as your Houston rent and car insurance come due.",
      "choices": {
        "A": {
          "label": "Send Full Requested Support",
          "summary": "Ease family urgency while reducing USD emergency cushion."
        },
        "B": {
          "label": "Send Fixed Monthly Diaspora Allocation",
          "summary": "Protect Houston rent, health deductible, and auto insurance first."
        },
        "C": {
          "label": "Co-Fund With Other Diaspora Relatives",
          "summary": "Share the obligation sustainably across family."
        }
      }
    },
    "pg": {
      "title": "Naija Family Billing Arrive Before Houston Rent & Auto Insurance",
      "description": "Relatives back home feel say dollars equal automatic surplus, asking for urgent support right when Houston rent and car insurance debit.",
      "choices": {
        "A": {
          "label": "Send Full Money Dem Request",
          "summary": "Help family sharp-sharp while reducing your USD safety net."
        },
        "B": {
          "label": "Send Fixed Monthly Remittance Cap",
          "summary": "Protect Houston rent, health deductible, and car cover first."
        },
        "C": {
          "label": "Split Support With Other Diaspora Relatives",
          "summary": "Share home bills sustainably across family."
        }
      }
    }
  },
  "us_hou_12_suburban_isolation_vs_alief_community": {
    "en": {
      "title": "Car-Centric Suburban Isolation vs. Houston's Vibrant Nigerian Community",
      "description": "Houston's sprawling suburbs can feel isolating if you lack a car—yet Southwest Houston (Alief/Bissonnet/Sugar Land) hosts one of the largest Nigerian communities outside Nigeria.",
      "choices": {
        "A": {
          "label": "Plug Into Houston Nigerian Community & Faith/Tech Groups",
          "summary": "Gain warm housing leads, carpool help, and familiar food."
        },
        "B": {
          "label": "Shop Bulk Nigerian Staples in Southwest Houston",
          "summary": "Lower monthly grocery spend while enjoying home meals."
        },
        "C": {
          "label": "Stay Isolated Working Long Remote Hours",
          "summary": "Let homesickness and stress accumulate."
        }
      }
    },
    "pg": {
      "title": "Sprawling Houston Isolation vs. Southwest Naija Community",
      "description": "Houston suburbs fit lonely without car—until you link up with Southwest Houston (Alief/Bissonnet/Sugar Land), one of the biggest Naija hubs outside Nigeria.",
      "choices": {
        "A": {
          "label": "Plug Into Houston Naija Tech & Faith Communities",
          "summary": "Find house leads, carpool partners, and authentic community energy."
        },
        "B": {
          "label": "Shop Bulk Nigerian Staples Around Southwest Houston",
          "summary": "Cut monthly grocery spend and eat proper home food."
        },
        "C": {
          "label": "Lock In Solo Working Extra Remote Hours",
          "summary": "Allow homesickness and burnout climb quietly."
        }
      }
    }
  },
  "us_hou_13_texas_zero_state_tax_savings": {
    "en": {
      "title": "Texas 0% State Income Tax Take-Home Advantage",
      "description": "Comparing your Houston net payslip against peers in high-tax US states reveals meaningful monthly take-home savings because Texas levies zero state personal income tax.",
      "choices": {
        "A": {
          "label": "Automate Transfer of Savings Into High-Yield USD Account",
          "summary": "Build a 3–6 month Houston emergency + deductible fund."
        },
        "B": {
          "label": "Contribute to Employer 401(k) Match",
          "summary": "Capture free employer retirement matching."
        },
        "C": {
          "label": "Upgrade Lifestyle & Car Payment Immediately",
          "summary": "Erode the Texas tax advantage through higher fixed debt."
        }
      }
    },
    "pg": {
      "title": "Texas 0% State Income Tax Boost Your Net Take-Home Pay",
      "description": "Comparing your Houston payslip with friends for high-tax US states show strong extra net cash because Texas take zero state personal income tax.",
      "choices": {
        "A": {
          "label": "Auto-Save the Difference Into High-Yield USD Account",
          "summary": "Build 3–6 month Houston rent + hospital deductible reserve."
        },
        "B": {
          "label": "Contribute to Capture Employer 401(k) Match",
          "summary": "Collect free retirement match from your company."
        },
        "C": {
          "label": "Upgrade Car Note & Luxury Flat Immediately",
          "summary": "Chop away Texas tax advantage inside higher monthly bills."
        }
      }
    }
  },
  "us_hou_14_houston_career_offer_with_relocation": {
    "en": {
      "title": "Houston Salaried Offer With Sign-On / Relocation Bonus & Health Plan",
      "description": "You convert an interview in Houston's energy, medical, or software corridor into a full-time offer with comprehensive health benefits and a sign-on bonus.",
      "choices": {
        "A": {
          "label": "Accept Offer & Fund Full Health Deductible Reserve",
          "summary": "Eliminate medical-bill shock risk immediately."
        },
        "B": {
          "label": "Negotiate Relocation Stipend & Start Date",
          "summary": "Offset upfront deposit and car setup costs."
        },
        "C": {
          "label": "Keep Modest Rent for Year 1",
          "summary": "Maximize savings rate while settling into Houston."
        }
      }
    },
    "pg": {
      "title": "Full-Time Houston Offer With Sign-On Bonus & Health Insurance",
      "description": "Your interview inside Houston's energy, medical, or tech corridor click into permanent salaried job with full benefits and sign-on bonus.",
      "choices": {
        "A": {
          "label": "Accept Offer & Fund Full Health Deductible Buffer",
          "summary": "Kill out-of-pocket medical shock risk from Day 1."
        },
        "B": {
          "label": "Negotiate Relocation Cash & Flexible Start Date",
          "summary": "Cover apartment deposit and car setup expenses cleanly."
        },
        "C": {
          "label": "Keep Modest Rent for First Full Year",
          "summary": "Stack USD savings fast while settling into career."
        }
      }
    }
  },
  "us_hou_15_graduate_assistantship_tuition_waiver": {
    "en": {
      "title": "Graduate Research/Teaching Assistantship (GRA/GTA) Stipend & In-State Tuition",
      "description": "Your Houston university department offers a 20-hour/week GRA or GTA appointment providing a monthly stipend and in-state tuition waiver.",
      "choices": {
        "A": {
          "label": "Accept GRA/GTA & Secure Campus SSN Eligibility",
          "summary": "Unlock legal on-campus stipend and SSN application."
        },
        "B": {
          "label": "Pair With Summer CPT Internship Planning",
          "summary": "Maximize Year-1 earnings within F-1 regulations."
        },
        "C": {
          "label": "Use Tuition Savings to Build Emergency Buffer",
          "summary": "Protect against medical deductibles and summer AC spikes."
        }
      }
    },
    "pg": {
      "title": "Houston University GRA/GTA Stipend & In-State Tuition Waiver",
      "description": "Your department offer 20-hour/week Graduate Research or Teaching Assistantship with monthly stipend plus in-state tuition waiver.",
      "choices": {
        "A": {
          "label": "Accept GRA/GTA & Trigger Legal Campus SSN",
          "summary": "Unlock steady campus salary and Social Security Number eligibility."
        },
        "B": {
          "label": "Pair With Summer CPT Internship Plan",
          "summary": "Maximize Year-1 USD income cleanly inside F-1 rules."
        },
        "C": {
          "label": "Lock Tuition Savings Inside Emergency Buffer",
          "summary": "Protect against summer AC spikes and hospital deductibles."
        }
      }
    }
  },
  "us_hou_16_f1_sevis_full_course_load": {
    "en": {
      "title": "F-1 SEVIS Full-Course-Load Rule & Semester Tuition Billing",
      "description": "Your Houston university bursar posts next semester's international tuition and mandatory student health insurance charge—staying enrolled full-time is compulsory to keep your F-1 SEVIS record active.",
      "choices": {
        "A": {
          "label": "Enroll in University 4-Part Tuition Payment Plan",
          "summary": "Keep SEVIS active cleanly while smoothing USD cashflow."
        },
        "B": {
          "label": "Clear Full Semester Balance Upfront",
          "summary": "Avoid instalment admin fees with a heavier immediate cash bite."
        },
        "C": {
          "label": "Delay Payment Past Bursar Drop Date",
          "summary": "Risk class drop and urgent DSO SEVIS intervention."
        }
      }
    },
    "pg": {
      "title": "F-1 SEVIS Full-Time Credit Mandate & Bursar Tuition Bill",
      "description": "Houston university bursar drop next term international tuition and student health bill—staying full-time mandatory to protect F-1 SEVIS status.",
      "choices": {
        "A": {
          "label": "Join University 4-Part Tuition Payment Plan",
          "summary": "Keep SEVIS active cleanly while easing single-month USD hit."
        },
        "B": {
          "label": "Pay Full Semester Balance Once",
          "summary": "Avoid instalment fees with heavier upfront cash bite."
        },
        "C": {
          "label": "Miss Bursar Drop Date",
          "summary": "Risk class deregistration and urgent DSO SEVIS panic."
        }
      }
    }
  },
  "us_hou_17_campus_20hr_cap_break_planning": {
    "en": {
      "title": "F-1 On-Campus 20-Hour Cap vs. Unauthorized Off-Campus Temptation",
      "description": "During the Houston semester, F-1 rules restrict you strictly to 20 hours/week on campus—a local acquaintance offers cash off-campus shifts that would violate US immigration law.",
      "choices": {
        "A": {
          "label": "Decline Cash Off-Campus Work & Apply Higher-Pay Campus Lab",
          "summary": "Keep F-1 status spotless for future CPT/OPT and H-1B."
        },
        "B": {
          "label": "Consult DSO About Legal CPT Eligibility Next Term",
          "summary": "Plan authorized paid industry work cleanly."
        },
        "C": {
          "label": "Trim Groceries & Stay Strictly Within Campus Pay",
          "summary": "Stretch USD buffer tightly without legal risk."
        }
      }
    },
    "pg": {
      "title": "F-1 Strict 20-Hr Campus Cap vs. Illegal Off-Campus Cash Offer",
      "description": "During Houston semester, F-1 visa strictly allow 20 hrs/week on campus—one acquaintance offer off-campus cash shift wey fit cancel your US visa.",
      "choices": {
        "A": {
          "label": "Reject Off-Campus Cash & Chase Higher-Pay Campus Lab",
          "summary": "Keep F-1 record spotless for future CPT, OPT, and H-1B."
        },
        "B": {
          "label": "Meet DSO Early to Plan Legal CPT Next Term",
          "summary": "Line up authorized paid industry internship cleanly."
        },
        "C": {
          "label": "Tighten Groceries & Live Strictly Inside Campus Pay",
          "summary": "Guard USD reserve safely with zero immigration risk."
        }
      }
    }
  },
  "us_hou_18_opt_90day_unemployment_countdown": {
    "en": {
      "title": "USCIS OPT 90-Day Unemployment Clock Ticks Upward",
      "description": "Your post-completion OPT unemployment counter climbs while Houston corporate interviews drag across multiple rounds—reaching 90 cumulative unemployment days ends OPT status.",
      "choices": {
        "A": {
          "label": "Take Qualified Contract / Unpaid Research Role in Field",
          "summary": "Stop the 90-day OPT clock legally while closing salaried offers."
        },
        "B": {
          "label": "Invest in Targeted Houston Career Coach & Mock Interviews",
          "summary": "Spend modest USD to accelerate final-round conversion."
        },
        "C": {
          "label": "Wait Only for Dream Fortune-500 Callback",
          "summary": "Let the 90-day OPT clock climb dangerously close to limit."
        }
      }
    },
    "pg": {
      "title": "USCIS OPT 90-Day Unemployment Clock Dey Count Up",
      "description": "Your post-completion OPT unemployment days keep climbing as Houston interviews stretch across rounds—passing 90 days end OPT legal status.",
      "choices": {
        "A": {
          "label": "Take Legal Field Contract / Research Role Sharp-Sharp",
          "summary": "Pause the 90-day OPT clock cleanly while closing salaried offers."
        },
        "B": {
          "label": "Pay Houston Career Coach for Mock Interviews",
          "summary": "Spend modest USD to convert final rounds faster."
        },
        "C": {
          "label": "Wait Strictly for Dream Fortune-500 Email",
          "summary": "Let 90-day OPT clock climb dangerously near redline."
        }
      }
    }
  },
  "us_hou_19_us_credential_evaluation_fees": {
    "en": {
      "title": "WES Credential Evaluation & Texas Licensing Exam Fees",
      "description": "Houston hospitals, engineering consultancies, and finance teams require a NACES/WES course-by-course evaluation or Texas board exam registration before advancing your application.",
      "choices": {
        "A": {
          "label": "Complete WES Evaluation & Target Verified Houston Employers",
          "summary": "Unlock regulated salaried roles across Texas Medical Center & Energy Corridor."
        },
        "B": {
          "label": "Target Non-Licensed Tech/Operations Roles First",
          "summary": "Build USD income first before paying full licensing fees."
        },
        "C": {
          "label": "Delay Credentialing While Burning Monthly Rent",
          "summary": "Prolong job hunt and drain savings runway."
        }
      }
    },
    "pg": {
      "title": "WES Degree Evaluation & Texas Licensing Board Fees",
      "description": "Houston hospitals, engineering firms, and finance teams ask for NACES/WES course-by-course evaluation or Texas board exam fees before moving forward.",
      "choices": {
        "A": {
          "label": "Pay WES Evaluation & Target Licensed Houston Sponsors",
          "summary": "Open regulated salaried roles in Med Center & Energy Corridor."
        },
        "B": {
          "label": "Target Non-Licensed Tech/Ops Roles First",
          "summary": "Earn USD first before funding full board licensing."
        },
        "C": {
          "label": "Postpone Credential Check While Rent Dey Run",
          "summary": "Stretch job search and drain dollar buffer."
        }
      }
    }
  },
  "us_hou_20_h1b_at_will_layoff_60day_rule": {
    "en": {
      "title": "US At-Will Restructuring & 60-Day H-1B Grace Period Anxiety",
      "description": "Quarterly restructuring rumors ripple through Houston's energy and tech corridor—under US at-will employment, an H-1B layoff triggers a strict 60-day grace period to transfer sponsors.",
      "choices": {
        "A": {
          "label": "Keep 6-Month Liquid USD Buffer & Warm Sponsor Network",
          "summary": "Neutralize at-will layoff anxiety with proactive readiness."
        },
        "B": {
          "label": "Deliver High-Visibility Project & Document Impact",
          "summary": "Strengthen internal standing during quarterly reviews."
        },
        "C": {
          "label": "Ignore Warning Signs & Lock Into High Fixed Car/Rent Debt",
          "summary": "Amplify financial stress if restructuring hits."
        }
      }
    },
    "pg": {
      "title": "US At-Will Restructuring & 60-Day H-1B Grace Period Pressure",
      "description": "Restructuring gist enter Houston energy and tech offices—under US at-will rules, H-1B layoff leave strict 60-day window to transfer sponsor.",
      "choices": {
        "A": {
          "label": "Hold 6-Month Liquid USD Reserve & Warm Sponsor Contacts",
          "summary": "Kill layoff fear with solid backup readiness."
        },
        "B": {
          "label": "Lead High-Impact Project & Document Wins",
          "summary": "Strengthen internal value ahead of company review."
        },
        "C": {
          "label": "Ignore Signals & Lock Heavy Car/Flat Payments",
          "summary": "Raise panic heavily if restructuring hit your team."
        }
      }
    }
  },
  "us_hou_21_401k_hsa_benefits_election": {
    "en": {
      "title": "30-Day US Benefits Window: PPO vs. HDHP+HSA & 401(k) Match",
      "description": "Within 30 days of starting your Houston salaried role, HR requires locking your annual medical plan (lower-deductible PPO vs. HDHP with HSA) and 401(k) employer match.",
      "choices": {
        "A": {
          "label": "Elect 401(k) Up to Employer Match & Balanced Health Plan",
          "summary": "Capture free employer retirement match and cap medical risk."
        },
        "B": {
          "label": "Pick Low-Premium HDHP & Fund HSA Deductible Buffer",
          "summary": "Save monthly premiums while building tax-free medical cash."
        },
        "C": {
          "label": "Skip 401(k) Match & Pick High-Cost Plan Blindly",
          "summary": "Leave free employer dollars on the table all year."
        }
      }
    },
    "pg": {
      "title": "30-Day US HR Benefits Window: PPO vs. HDHP+HSA & 401(k) Match",
      "description": "Inside first 30 days on your Houston job, HR require locking annual health plan (PPO vs. HDHP with HSA) plus company 401(k) retirement match.",
      "choices": {
        "A": {
          "label": "Lock Full 401(k) Employer Match & Balanced Health Plan",
          "summary": "Collect free company money and cap hospital surprise."
        },
        "B": {
          "label": "Pick Lower-Premium HDHP & Fund HSA Cash Buffer",
          "summary": "Cut monthly deductions while stacking tax-free medical cash."
        },
        "C": {
          "label": "Skip 401(k) Match & Pick Pricey Plan Blindly",
          "summary": "Leave free employer dollars behind all year."
        }
      }
    }
  },
  "ae_dxb_01_emirates_id_banking_gate": {
    "en": {
      "title": "Emirates ID Biometrics Processing Delays Full UAE Bank Account",
      "description": "While waiting for your medical fitness test, residency stamping, and Emirates ID card delivery, traditional Dubai banks delay full current accounts and cheque books.",
      "choices": {
        "A": {
          "label": "Track ICP Digital Emirates ID & Open Digital Bank",
          "summary": "Use UAE Pass digital Emirates ID to activate banking faster."
        },
        "B": {
          "label": "Request Employer WPS Payroll Card / Salary Letter",
          "summary": "Receive first salary smoothly while physical card arrives."
        },
        "C": {
          "label": "Withdraw Cash on Nigerian Foreign Card",
          "summary": "Incur steep ATM/FX spreads during onboarding."
        }
      }
    },
    "pg": {
      "title": "Emirates ID Biometrics Queue Hold Full Dubai Bank Account",
      "description": "While waiting for UAE medical fitness, visa stamping, and physical Emirates ID card, traditional Dubai banks hold full current account and cheque book.",
      "choices": {
        "A": {
          "label": "Check ICP Digital ID & Open Digital Bank",
          "summary": "Use UAE Pass digital ID activate regulated banking faster."
        },
        "B": {
          "label": "Use Employer WPS Payroll Card / Salary Letter",
          "summary": "Collect first AED salary smoothly while card dey print."
        },
        "C": {
          "label": "Keep Withdrawing From Nigerian Card",
          "summary": "Suffer heavy ATM and FX conversion fees during onboarding."
        }
      }
    }
  },
  "ae_dxb_02_ejari_and_postdated_cheques": {
    "en": {
      "title": "Dubai Annual Rent Cheques, Agency Commission & Ejari Registration",
      "description": "Moving out of short-term accommodation into an official Dubai apartment requires post-dated rent cheques (typically 1–4 cheques/year), security deposit, agency fee, and Ejari registration.",
      "choices": {
        "A": {
          "label": "Negotiate 4-to-6 Cheques With Verified Ejari",
          "summary": "Spread annual rent into quarterly payments with full DLD legal protection."
        },
        "B": {
          "label": "Stay in Licensed Monthly Hotel-Apartment Initially",
          "summary": "Avoid annual cheque commitment while settling into Dubai."
        },
        "C": {
          "label": "Take Informal Unregistered Partition Bedspace",
          "summary": "Cut cash outlay sharply but carry eviction and zero-Ejari risk."
        }
      }
    },
    "pg": {
      "title": "Dubai Annual Rent Cheques, Agent Commission & Ejari Registration",
      "description": "Renting proper Dubai flat need post-dated rent cheques (1–4 cheques/yr), security deposit, agency fee, and official DLD Ejari certificate.",
      "choices": {
        "A": {
          "label": "Negotiate 4-to-6 Cheques With Registered Ejari",
          "summary": "Break annual rent into quarterly cheques under legal Dubai protection."
        },
        "B": {
          "label": "Use Licensed Monthly Hotel-Apartment First",
          "summary": "Dodge heavy cheque commitment while settling into Dubai."
        },
        "C": {
          "label": "Enter Unregistered Partition Bedspace",
          "summary": "Save cash fast today, but eviction and zero-Ejari risk high."
        }
      }
    }
  },
  "ae_dxb_03_dewa_deposit_and_housing_fee": {
    "en": {
      "title": "DEWA Activation Deposit & 5% Dubai Municipality Housing Fee",
      "description": "Activating electricity and water on your new Ejari lease requires a refundable DEWA security deposit upfront, plus the recurring 5% annual-rent Dubai Municipality Housing Fee billed monthly.",
      "choices": {
        "A": {
          "label": "Pay DEWA Deposit & Confirm Chiller-Free Lease",
          "summary": "Avoid separate district-cooling bills in summer."
        },
        "B": {
          "label": "Budget Extra for Separate District Cooling (Empower)",
          "summary": "Account for summer AC cooling charges on non-chiller-free units."
        },
        "C": {
          "label": "Skip Cooling Cost Check Before Signing",
          "summary": "Face unexpected summer AC invoices."
        }
      }
    },
    "pg": {
      "title": "DEWA Utility Deposit & 5% Dubai Municipality Housing Fee",
      "description": "Turning on light and water on new Ejari lease need refundable DEWA security deposit upfront plus recurring 5% Dubai Municipality housing fee monthly.",
      "choices": {
        "A": {
          "label": "Pay DEWA Deposit & Pick Chiller-Free Apartment",
          "summary": "Dodge separate Empower/Lootah district AC cooling charges in summer."
        },
        "B": {
          "label": "Budget Extra for Separate District Cooling",
          "summary": "Plan monthly buffer for summer chiller bills on non-chiller-free flats."
        },
        "C": {
          "label": "Sign Lease Without Checking AC Chiller Terms",
          "summary": "Risk heavy surprise summer cooling bills."
        }
      }
    }
  },
  "ae_dxb_04_iloe_mandatory_subscription": {
    "en": {
      "title": "Mandatory ILOE Unemployment Insurance Enrollment Deadline",
      "description": "As a newly employed worker in Dubai, you must subscribe to the UAE's Involuntary Loss of Employment (ILOE) scheme within 4 months of work-permit issuance or face MoHRE administrative fines.",
      "choices": {
        "A": {
          "label": "Subscribe Annually on iloe.ae Immediately",
          "summary": "Pay low annual fee, avoid fines, and build job-loss protection."
        },
        "B": {
          "label": "Set Up Monthly ILOE Auto-Pay",
          "summary": "Keep coverage active with minimal monthly outflow."
        },
        "C": {
          "label": "Miss the 4-Month Deadline",
          "summary": "Incur MoHRE fine and block future work-permit renewals."
        }
      }
    },
    "pg": {
      "title": "Mandatory UAE ILOE Unemployment Insurance Deadline",
      "description": "Once you start work in Dubai, UAE law require you register inside Involuntary Loss of Employment (ILOE) scheme within 4 months or collect MoHRE fine.",
      "choices": {
        "A": {
          "label": "Pay Full Annual ILOE Plan on iloe.ae Sharp-Sharp",
          "summary": "Clear small annual fee, escape fines, and gain job-loss protection."
        },
        "B": {
          "label": "Turn On Monthly ILOE Auto-Pay",
          "summary": "Stay compliant with tiny monthly AED deduction."
        },
        "C": {
          "label": "Miss the 4-Month Registration Window",
          "summary": "Attract AED 400 MoHRE fine and block work permit renewal."
        }
      }
    }
  },
  "ae_dxb_05_dubai_mandatory_health_insurance": {
    "en": {
      "title": "Dubai Health Insurance Coverage Tier & Clinic Co-Pay Check",
      "description": "Dubai law mandates health insurance for all residents—employers must cover employees—but entry-level Essential Benefits Plans carry narrow clinic networks and co-pays.",
      "choices": {
        "A": {
          "label": "Confirm In-Network DHA Clinic Before Visiting",
          "summary": "Keep co-pay minimal and avoid rejected reimbursement claims."
        },
        "B": {
          "label": "Top Up to Broader Network Policy (If Self-Sponsored)",
          "summary": "Pay higher annual premium for wider Dubai hospital access."
        },
        "C": {
          "label": "Visit Out-of-Network Private Hospital",
          "summary": "Pay steep full cash billing out of pocket."
        }
      }
    },
    "pg": {
      "title": "Dubai Mandatory Health Insurance Network & Clinic Co-Pay Check",
      "description": "Dubai law require health cover for all residents, but basic Essential Benefits Plans get limited clinic networks and out-of-pocket co-pays.",
      "choices": {
        "A": {
          "label": "Verify In-Network DHA Clinic First",
          "summary": "Keep hospital co-pay tiny and stop rejected claims."
        },
        "B": {
          "label": "Upgrade Insurance Tier (If Self-Sponsored)",
          "summary": "Pay higher annual premium make you enter wider Dubai hospitals."
        },
        "C": {
          "label": "Walk Enter Out-of-Network Private Hospital",
          "summary": "Pay steep full cash invoice straight from wallet."
        }
      }
    }
  },
  "ae_dxb_06_rta_nol_metro_commute": {
    "en": {
      "title": "Dubai Metro / RTA Nol Zone Fares & Peak-Hour Commute",
      "description": "Living in more affordable zones (Deira, Al Nahda, International City, or Sharjah border) lowers rent but increases daily RTA Nol Metro/bus zone fares and summer heat commute strain.",
      "choices": {
        "A": {
          "label": "Load Monthly RTA Nol Pass for Your Zones",
          "summary": "Cap monthly Metro and bus transit spending predictably."
        },
        "B": {
          "label": "Pay-As-You-Go Silver Nol Card",
          "summary": "Flexible for hybrid remote schedules."
        },
        "C": {
          "label": "Use Careem / Dubai Taxis Daily in Summer Heat",
          "summary": "Avoid heat fatigue at significantly higher monthly spend."
        }
      }
    },
    "pg": {
      "title": "Dubai Metro RTA Nol Card Zones & Commute Heat Management",
      "description": "Staying inside Deira, Al Nahda, International City, or Sharjah border cut rent, though RTA Nol zone fares and summer heat commute fit add pressure.",
      "choices": {
        "A": {
          "label": "Load Monthly RTA Nol Pass Cover Your Zones",
          "summary": "Lock predictable Metro and bus spending every month."
        },
        "B": {
          "label": "Use Pay-As-You-Go Silver Nol Card",
          "summary": "Good option if you get hybrid remote work days."
        },
        "C": {
          "label": "Take Careem / Dubai Taxi Daily Inside Heat",
          "summary": "Stay cool door-to-door, though transport spend go shoot up fast."
        }
      }
    }
  },
  "ae_dxb_07_mohre_offer_and_scam_verification": {
    "en": {
      "title": "Job-Offer Verification & Recruitment Fee Scam Prevention",
      "description": "During your Dubai job search, a recruitment agency demands an upfront 'visa processing fee'—which is illegal under UAE MoHRE labour law (employers must bear recruitment and work-permit costs).",
      "choices": {
        "A": {
          "label": "Verify Offer Directly via MoHRE / Official Employer Portal",
          "summary": "Reject any agency asking for upfront visa fees."
        },
        "B": {
          "label": "Report Suspicious Agency & Keep Applying Direct",
          "summary": "Protect cash runway and target verified corporate portals."
        },
        "C": {
          "label": "Pay Unverified Agent 'Processing Fee'",
          "summary": "Risk losing hard-earned AED savings to a scam."
        }
      }
    },
    "pg": {
      "title": "Job Offer Check & Fake Recruitment Visa-Fee Scam Alert",
      "description": "Inside Dubai job hunt, one agency ask you for upfront 'visa processing fee'—which illegal under UAE MoHRE labour law (employers pay visa fees).",
      "choices": {
        "A": {
          "label": "Check Offer Directly on MoHRE / Employer Portal",
          "summary": "Reject any agent demanding money for UAE employment visa."
        },
        "B": {
          "label": "Report Agent & Apply Direct to Corporate Sites",
          "summary": "Protect your AED savings and target legitimate employers."
        },
        "C": {
          "label": "Pay Fake Agent 'Processing Fee'",
          "summary": "Big chance to lose your AED runway to visa scam."
        }
      }
    }
  },
  "ae_dxb_08_visit_to_work_visa_runway_pressure": {
    "en": {
      "title": "Job-Seeker Visa Expiry Countdown & Legal Status Renewal",
      "description": "Your job-seeker or entry visa validity approaches its deadline before a signed employment contract clears—requiring a lawful visa extension or status change to avoid daily overstay fines.",
      "choices": {
        "A": {
          "label": "Apply for Lawful ICP/GDRFA Extension Before Expiry",
          "summary": "Stay 100% compliant while finalizing interviews."
        },
        "B": {
          "label": "Accelerate Direct Outreach & Accept Bridge Role",
          "summary": "Secure employer-sponsored residence visa rapidly."
        },
        "C": {
          "label": "Overstay While Waiting on Verbal Promise",
          "summary": "Accumulate daily ICP fines and risk immigration ban."
        }
      }
    },
    "pg": {
      "title": "Job-Seeker Entry Visa Countdown & Legal Status Renewal",
      "description": "Your visit or job-seeker visa expiry date dey close in before employment contract land—requiring legal extension so daily overstay fines no go start.",
      "choices": {
        "A": {
          "label": "Pay Lawful ICP/GDRFA Visa Extension Before Expiry",
          "summary": "Stay 100% legal inside UAE while closing job interviews."
        },
        "B": {
          "label": "Push Direct Outreach & Take Bridge Offer",
          "summary": "Secure employer-sponsored residence visa fast."
        },
        "C": {
          "label": "Overstay Visa Waiting on Verbal Promise",
          "summary": "Pile up daily ICP fines and risk immigration ban."
        }
      }
    }
  },
  "ae_dxb_09_student_part_time_permit_requirement": {
    "en": {
      "title": "UAE University Student Part-Time Work Permit Compliance",
      "description": "To work part-time in Dubai on a university-sponsored student visa, you must hold proper university NOC and MoHRE/Free Zone juvenile or student training/work authorization.",
      "choices": {
        "A": {
          "label": "Obtain University NOC & Legal Part-Time Permit",
          "summary": "Work compliantly in campus, retail, or Free Zone internships."
        },
        "B": {
          "label": "Apply for Paid Free-Zone University Internship",
          "summary": "Build UAE work experience cleanly under academic sponsorship."
        },
        "C": {
          "label": "Skip Part-Time Work & Manage Savings Strictly",
          "summary": "Preserve full study focus while relying on arrival runway."
        }
      }
    },
    "pg": {
      "title": "Dubai University Student Part-Time Work NOC & Permit Check",
      "description": "To work part-time inside Dubai on university student visa, you must carry school NOC plus legal MoHRE or Free Zone student training permit.",
      "choices": {
        "A": {
          "label": "Get University NOC & Legal Part-Time Permit",
          "summary": "Work clean inside campus, retail, or Free Zone internships."
        },
        "B": {
          "label": "Take Paid Free-Zone University Internship",
          "summary": "Earn steady AED and UAE experience under school sponsorship."
        },
        "C": {
          "label": "Skip Part-Time Work & Guard Runway Tightly",
          "summary": "Focus full head on degree using arrival cash buffer."
        }
      }
    }
  },
  "ae_dxb_10_summer_heat_and_vat_grocery_budget": {
    "en": {
      "title": "45°C Dubai Summer Heat & 5% VAT Imported Grocery Costs",
      "description": "Between May and September, extreme outdoor heat raises indoor cooling usage and pushes more shopping toward air-conditioned malls and delivery apps, with 5% UAE VAT on goods.",
      "choices": {
        "A": {
          "label": "Batch-Shop at Value Hypermarkets (Viva/Lulu/Carrefour)",
          "summary": "Keep grocery spend disciplined and avoid delivery surcharges."
        },
        "B": {
          "label": "Cook Nigerian Staples From Deira / Al Karama Markets",
          "summary": "Source yam, garri, and spices affordably."
        },
        "C": {
          "label": "Order Daily Food Delivery During Summer",
          "summary": "Inflate monthly food burn rapidly."
        }
      }
    },
    "pg": {
      "title": "45°C Dubai Summer Heat & 5% VAT Grocery/Delivery Pressure",
      "description": "From May to September, scorching outside heat drive AC usage up and tempt daily delivery apps with 5% UAE VAT stacked on every order.",
      "choices": {
        "A": {
          "label": "Buy Bulk at Value Hypermarkets (Viva/Lulu/Carrefour)",
          "summary": "Keep monthly food controlled and cut delivery surcharges."
        },
        "B": {
          "label": "Cook Naija Food From Deira / Al Karama Markets",
          "summary": "Source yam, garri, and pepper affordably in Dubai."
        },
        "C": {
          "label": "Order Talabat / Careem Food Almost Every Day",
          "summary": "Make food + delivery + VAT inflate monthly burn sharp-sharp."
        }
      }
    }
  },
  "ae_dxb_11_diaspora_remittance_aed_ngn": {
    "en": {
      "title": "Family Support Request Back in Lagos (AED/NGN Remittance)",
      "description": "Family back home expect quick transfers from Dubai, arriving in the same quarter your next post-dated rent cheque is scheduled to clear.",
      "choices": {
        "A": {
          "label": "Protect Rent Cheque Balance First, Send Capped Support",
          "summary": "Ensure your UAE bank never bounces a rent cheque while helping home."
        },
        "B": {
          "label": "Send Full Requested Amount",
          "summary": "Meet family request immediately but risk tight cheque clearance."
        },
        "C": {
          "label": "Schedule Remittance Right After Monthly Salary Credit",
          "summary": "Align home support cleanly with WPS payday."
        }
      }
    },
    "pg": {
      "title": "Lagos Family Billing Land Same Quarter As Post-Dated Rent Cheque",
      "description": "People for home expect fast AED transfer from Dubai inside same quarter your post-dated apartment rent cheque suppose clear bank.",
      "choices": {
        "A": {
          "label": "Protect Rent Cheque Balance First & Cap Transfer",
          "summary": "Ensure UAE rent cheque never bounce while still helping home."
        },
        "B": {
          "label": "Send Full Requested Money Sharp-Sharp",
          "summary": "Settle home urgency today, though cheque clearance go tight."
        },
        "C": {
          "label": "Schedule Transfer Right After Monthly WPS Salary",
          "summary": "Time Naija remittance cleanly after monthly paycheck drop."
        }
      }
    }
  },
  "ae_dxb_12_fast_paced_expat_burnout": {
    "en": {
      "title": "High-Pressure Dubai Work Culture & Transient Expat Isolation",
      "description": "Long commercial hours and a fast-moving expat scene leave you physically drained and missing close community ties from Lagos.",
      "choices": {
        "A": {
          "label": "Join Dubai Nigerian Professional & Faith Communities",
          "summary": "Build grounded friendships and career referrals."
        },
        "B": {
          "label": "Use Free Outdoor Parks/Beaches in Cooler Months",
          "summary": "Reset mentally without Dubai luxury brunch spend."
        },
        "C": {
          "label": "Keep Up With High-Spend Expat Nightlife",
          "summary": "Relieve boredom temporarily while draining AED savings."
        }
      }
    },
    "pg": {
      "title": "Fast-Paced Dubai Hustle & Expat Transient Loneliness",
      "description": "Long work hours and everybody-dey-move expat lifestyle wear you out and make you miss genuine Naija community bond.",
      "choices": {
        "A": {
          "label": "Connect With Naija Professionals & Faith Circles",
          "summary": "Build solid friends and insider job leads across Dubai."
        },
        "B": {
          "label": "Relax at Free Public Beaches & Parks Cooler Months",
          "summary": "Reset head cleanly without paying Dubai luxury brunch money."
        },
        "C": {
          "label": "Chase High-Spend Marina Nightlife Every Weekend",
          "summary": "Kill boredom small time while draining AED reserve fast."
        }
      }
    }
  },
  "ae_dxb_13_zero_personal_income_tax_advantage": {
    "en": {
      "title": "0% UAE Personal Income Tax Accelerates Savings Buffer",
      "description": "With zero personal income tax on your Dubai salary, your gross-to-net retention is dramatically higher than in Europe or North America—creating a rare chance to stack reserves quickly.",
      "choices": {
        "A": {
          "label": "Ring-Fence Next 2 Rent Cheques + 3-Month Emergency Fund",
          "summary": "Eliminate Dubai cheque anxiety completely."
        },
        "B": {
          "label": "Keep Lean Housing & Invest Monthly Surplus",
          "summary": "Convert 0% tax into long-term wealth."
        },
        "C": {
          "label": "Upgrade Immediately to Downtown Luxury Tower",
          "summary": "Absorb tax advantage into higher rent and DEWA."
        }
      }
    },
    "pg": {
      "title": "0% UAE Personal Income Tax Help You Stack Emergency Buffer Fast",
      "description": "With zero personal income tax on Dubai salary, your take-home percentage higher well than Europe or North America—great window to lock savings.",
      "choices": {
        "A": {
          "label": "Lock Next 2 Rent Cheques + 3-Month Safety Reserve",
          "summary": "Clear Dubai post-dated cheque stress forever."
        },
        "B": {
          "label": "Stay in Modest Flat & Invest Monthly Surplus",
          "summary": "Convert 0% tax advantage into real wealth cushion."
        },
        "C": {
          "label": "Move Sharp-Sharp Into Downtown Luxury Tower",
          "summary": "Spend the entire tax advantage inside heavy rent and DEWA."
        }
      }
    }
  },
  "ae_dxb_14_employer_housing_or_flight_allowance": {
    "en": {
      "title": "Probation Completion Unlocks Annual Flight Ticket & Salary Upgrade",
      "description": "Completing your 6-month UAE probation unlocks contract perks such as annual Lagos return-flight allowance or a performance salary review.",
      "choices": {
        "A": {
          "label": "Bank Allowance Toward Annual Rent & Emergency Fund",
          "summary": "Turn perks into lasting financial margin."
        },
        "B": {
          "label": "Use Flight Allowance for Restorative Trip Home",
          "summary": "Reconnect with family in Lagos without draining savings."
        },
        "C": {
          "label": "Negotiate Housing Stipend Upgrade",
          "summary": "Offset Ejari renewal increase."
        }
      }
    },
    "pg": {
      "title": "Probation Complete Unlock Annual Lagos Flight & Salary Review",
      "description": "Passing 6-month UAE probation unlock contract perks like yearly return ticket back to Lagos or performance salary boost.",
      "choices": {
        "A": {
          "label": "Save Allowance Toward Rent Cheque & Emergency Cash",
          "summary": "Turn work perk into solid financial breathing room."
        },
        "B": {
          "label": "Use Flight Ticket Go Refresh With Family in Lagos",
          "summary": "See loved ones back home without touching rent buffer."
        },
        "C": {
          "label": "Negotiate Higher Monthly Housing Stipend",
          "summary": "Cushion upcoming Ejari renewal rent jump."
        }
      }
    }
  },
  "ae_dxb_15_dewa_deposit_refund_or_scholarship": {
    "en": {
      "title": "Dubai University Merit Scholarship or Paid Campus/Free-Zone Role",
      "description": "Strong first-semester results at your Dubai campus earn a tuition merit discount or a paid internship with a Dubai Internet City / DIFC partner.",
      "choices": {
        "A": {
          "label": "Apply Merit Discount Directly to Next Tuition Instalment",
          "summary": "Cut NGN-to-AED conversion pressure."
        },
        "B": {
          "label": "Accept Paid Free-Zone Internship (With University NOC)",
          "summary": "Earn steady AED monthly income legally."
        },
        "C": {
          "label": "Build Network for Post-Graduation Employment Visa",
          "summary": "Convert internship into full-time sponsorship."
        }
      }
    },
    "pg": {
      "title": "Dubai Merit Scholarship or Paid Internet City / DIFC Internship",
      "description": "Strong first-semester university grades earn tuition merit discount or paid Free-Zone internship inside Dubai Internet City / DIFC.",
      "choices": {
        "A": {
          "label": "Put Merit Discount Straight Against Tuition Fee",
          "summary": "Cut NGN-to-AED school fee conversion stress."
        },
        "B": {
          "label": "Take Paid Free-Zone Internship With School NOC",
          "summary": "Earn clean monthly AED income legally."
        },
        "C": {
          "label": "Network Hard for Post-Graduation Sponsorship Role",
          "summary": "Convert internship directly into full-time UAE job visa."
        }
      }
    }
  },
  "ae_dxb_16_dubai_tuition_instalment_cheque": {
    "en": {
      "title": "Dubai University Tuition Instalment & Annual Student Visa Renewal",
      "description": "Your Dubai international branch campus requests the next tuition instalment alongside annual university-sponsored student visa and Emirates ID renewal fees.",
      "choices": {
        "A": {
          "label": "Pay Tuition & Visa Renewal Ahead of Campus Deadline",
          "summary": "Keep student residence visa and portal access uninterrupted."
        },
        "B": {
          "label": "Apply for University Instalment Split With Finance Office",
          "summary": "Ease single-month AED cash pressure."
        },
        "C": {
          "label": "Delay Until Grace Period Warning",
          "summary": "Risk ICP daily overstay fines and exam registration block."
        }
      }
    },
    "pg": {
      "title": "Dubai Campus Tuition Instalment & Annual Student Visa Renewal",
      "description": "Your Dubai university branch request next tuition payment alongside yearly university-sponsored student visa and Emirates ID renewal.",
      "choices": {
        "A": {
          "label": "Clear Tuition & Visa Renewal Ahead of Deadline",
          "summary": "Keep student residence visa and portal active smoothly."
        },
        "B": {
          "label": "Arrange Campus Finance Office Instalment Split",
          "summary": "Reduce heavy single-month AED outflow."
        },
        "C": {
          "label": "Wait Till Grace Period Warning",
          "summary": "Risk daily ICP fines and exam registration block."
        }
      }
    }
  },
  "ae_dxb_17_student_dorm_vs_metro_commute": {
    "en": {
      "title": "Academic City Student Dorm Cost vs. Deira Flat + RTA Commute",
      "description": "Your Dubai campus residence charges premium monthly rates, tempting a move to a cheaper shared flat in Deira or Al Nahda—with longer daily RTA Metro and feeder bus transfers.",
      "choices": {
        "A": {
          "label": "Share Verified Flat Near Metro Station With Fellow Students",
          "summary": "Lower monthly housing burn while keeping commute manageable."
        },
        "B": {
          "label": "Stay in Campus Dorm Through Exam Term",
          "summary": "Preserve study hours and zero summer heat walk."
        },
        "C": {
          "label": "Move Far From Metro & Rely on Daily Taxis",
          "summary": "Wipe out rent savings with Careem/taxi bills."
        }
      }
    },
    "pg": {
      "title": "Academic City Dorm Cost vs. Deira Flat + RTA Metro Commute",
      "description": "Dubai student dorm rent high well, tempting a move to cheaper shared flat in Deira or Al Nahda with longer RTA Metro and feeder bus ride.",
      "choices": {
        "A": {
          "label": "Share Verified Flat Near Metro With Course Mates",
          "summary": "Trim monthly rent well while keeping Metro ride manageable."
        },
        "B": {
          "label": "Stay Inside Campus Dorm Through Exam Term",
          "summary": "Protect reading hours and dodge outdoor summer heat."
        },
        "C": {
          "label": "Move Far From Metro & Take Daily Taxis",
          "summary": "Chop away rent savings inside Careem/taxi fares."
        }
      }
    }
  },
  "ae_dxb_18_dubai_job_hunter_bedspace_fatigue": {
    "en": {
      "title": "Crowded Shared Bedspace Fatigue & Dubai Walk-In Networking Grind",
      "description": "Hunting for roles across DIFC, Business Bay, and Media City while living in a cramped shared Dubai room wears down sleep, confidence, and daily AED transport cash.",
      "choices": {
        "A": {
          "label": "Work From Free Dubai Public Libraries & Focused LinkedIn Outreach",
          "summary": "Preserve quiet focus and energy without paying cafe markups."
        },
        "B": {
          "label": "Upgrade Slightly to Cleaner 2-Person Partition Near Metro",
          "summary": "Spend modest extra AED to protect sleep before interviews."
        },
        "C": {
          "label": "Walk Door-to-Door in 43°C Heat Without Targeted Referrals",
          "summary": "Burn physical stamina and taxi cash with low callbacks."
        }
      }
    },
    "pg": {
      "title": "Crowded Bedspace Fatigue & Dubai Networking Hustle",
      "description": "Chasing roles around DIFC, Business Bay, and Media City from tight shared Dubai room wear down sleep, freshness, and daily AED transport money.",
      "choices": {
        "A": {
          "label": "Work From Free Dubai Libraries & Focused LinkedIn",
          "summary": "Protect quiet focus without paying pricey cafe bills."
        },
        "B": {
          "label": "Upgrade to Cleaner 2-Person Room Near Metro",
          "summary": "Spend modest extra AED so you rest well before interviews."
        },
        "C": {
          "label": "Waka Door-to-Door Inside 43°C Heat Without Referrals",
          "summary": "Drain strength and taxi money with very few callbacks."
        }
      }
    }
  },
  "ae_dxb_19_attestation_mofa_degree_rush": {
    "en": {
      "title": "Urgent UAE MOFA & Nigerian Degree Attestation for Work Permit",
      "description": "A Dubai employer is ready to issue your MoHRE skilled work permit, but requires your Nigerian university degree fully attested by Nigeria's Ministry of Foreign Affairs, UAE Embassy, and UAE MOFA.",
      "choices": {
        "A": {
          "label": "Pay Express Verified Attestation Courier Immediately",
          "summary": "Lock your skilled Dubai offer before the hiring slot closes."
        },
        "B": {
          "label": "Ask HR for Standard Non-Degree Title Bridge While Attesting",
          "summary": "Start onboarding faster while documents travel."
        },
        "C": {
          "label": "Delay Attestation Hoping Employer Waives It",
          "summary": "Risk MoHRE work-permit rejection and lost offer."
        }
      }
    },
    "pg": {
      "title": "Urgent UAE MOFA & Naija Degree Attestation for Work Permit",
      "description": "Dubai employer ready to run your MoHRE skilled work permit, but require Nigerian degree stamped by Nigeria Foreign Affairs, UAE Embassy, and UAE MOFA.",
      "choices": {
        "A": {
          "label": "Pay Express Verified Attestation Courier Sharp-Sharp",
          "summary": "Lock skilled Dubai job before hiring window close."
        },
        "B": {
          "label": "Ask HR Start Standard Bridge Title While Attesting",
          "summary": "Enter payroll faster while documents dey clear."
        },
        "C": {
          "label": "Delay Attestation Hoping HR Go Ignore Am",
          "summary": "Risk MoHRE work-permit rejection and losing job offer."
        }
      }
    }
  },
  "ae_dxb_20_uae_6month_probation_notice_law": {
    "en": {
      "title": "UAE 6-Month Probation Rules & Early Job-Switch Clause",
      "description": "Under UAE Federal Labour Law, your 6-month probation carries a 14-day termination notice—and switching to another UAE employer during probation requires 1 month's notice and recruitment-cost rules.",
      "choices": {
        "A": {
          "label": "Clear 6-Month Probation Cleanly & Build WPS Salary History",
          "summary": "Unlock full UAE contract protections and better bank credit."
        },
        "B": {
          "label": "Review MoHRE Contract Terms Carefully Before Any Move",
          "summary": "Avoid recruitment-cost disputes during Year 1."
        },
        "C": {
          "label": "Resign Impulsively Mid-Probation Without Written Offer",
          "summary": "Trigger visa cancellation clock and recruitment-fee friction."
        }
      }
    },
    "pg": {
      "title": "UAE 6-Month Probation Notice Law & Early Switch Rules",
      "description": "Under UAE Labour Law, 6-month probation carry 14-day termination notice—and switching UAE company inside probation trigger 1-month notice and cost rules.",
      "choices": {
        "A": {
          "label": "Clear 6-Month Probation Cleanly & Build WPS History",
          "summary": "Unlock full UAE worker rights and stronger bank credit."
        },
        "B": {
          "label": "Read MoHRE Contract Carefully Before Any Move",
          "summary": "Avoid recruitment-cost dispute inside Year 1."
        },
        "C": {
          "label": "Resign Sharp-Sharp Mid-Probation Without Offer",
          "summary": "Trigger visa cancellation clock and recruitment fee wahala."
        }
      }
    }
  },
  "ae_dxb_21_dubai_family_visit_visa_hosting": {
    "en": {
      "title": "Relatives Ask You to Sponsor Dubai Visit Visas & Host Them",
      "description": "With a tax-free Dubai salary and Emirates ID, relatives from Lagos ask you to sponsor their 30-day UAE visit visas, flights, and holiday hosting right before your next Ejari rent cheque clears.",
      "choices": {
        "A": {
          "label": "Set Clear Budget & Co-Share Visit Costs After Rent Cheque",
          "summary": "Host family warmly without threatening your Ejari balance."
        },
        "B": {
          "label": "Sponsor Full Visas, Flights & Dubai Mall Outings Solo",
          "summary": "Delight family while taking a steep hit to AED savings."
        },
        "C": {
          "label": "Explain Year-1 Cheque Commitments & Schedule for Year 2",
          "summary": "Protect financial runway while managing family disappointment."
        }
      }
    },
    "pg": {
      "title": "Relatives Ask You Sponsor Dubai Visit Visas & Host Dem",
      "description": "Since you earn tax-free AED on residence visa, people from Lagos ask you sponsor 30-day UAE visit visas, tickets, and hosting right before rent cheque clear.",
      "choices": {
        "A": {
          "label": "Set Clear Budget & Co-Share Trip After Rent Cheque",
          "summary": "Welcome family warmly without shaking Ejari account."
        },
        "B": {
          "label": "Pay Full Visas, Tickets & Dubai Mall Outings Solo",
          "summary": "Make family happy while taking big bite out of AED reserve."
        },
        "C": {
          "label": "Explain Year-1 Cheque Commitments & Plan Year 2",
          "summary": "Guard financial runway while managing family feelings."
        }
      }
    }
  },
  "ie_dub_01_irp_burgh_quay_registration": {
    "en": {
      "title": "Burgh Quay IRP Registration Appointment & €300 Fee",
      "description": "As a non-EEA national staying over 90 days in Dublin, you must book a first-time Irish Residence Permit (IRP) appointment at Burgh Quay and pay the €300 statutory registration fee.",
      "choices": {
        "A": {
          "label": "Book Burgh Quay Slot Immediately & Pay €300 Fee",
          "summary": "Secure your Stamp 1/1G/2 IRP card cleanly within 90 days."
        },
        "B": {
          "label": "Prepare Complete Proof Pack Before Appointment",
          "summary": "Bring passport, insurance, and employer/college letters to avoid rebooking."
        },
        "C": {
          "label": "Delay Booking Until Month 3",
          "summary": "Risk appointment backlog and temporary travel/work complications."
        }
      }
    },
    "pg": {
      "title": "Burgh Quay IRP Registration Queue & Mandatory €300 Fee",
      "description": "As non-EEA resident staying over 90 days inside Dublin, you must book first-time Irish Residence Permit (IRP) at Burgh Quay and pay €300 fee.",
      "choices": {
        "A": {
          "label": "Book Burgh Quay Appointment Now & Pay €300",
          "summary": "Collect Stamp 1/1G/2 IRP card cleanly inside 90-day rule."
        },
        "B": {
          "label": "Arrange Full Proof Pack Before Entering Office",
          "summary": "Carry passport, insurance, and employer/college letters make dem no bounce you."
        },
        "C": {
          "label": "Postpone Booking Until Month 3",
          "summary": "Risk heavy Burgh Quay queue backlog and work/travel delay."
        }
      }
    }
  },
  "ie_dub_02_revenue_emergency_tax": {
    "en": {
      "title": "Irish Emergency Tax (Up to 40%) Before PPSN & Revenue myAccount Sync",
      "description": "You start your first Dublin job before your PPSN is issued or before registering your employment on Revenue myAccount—triggering heavy Irish Emergency Tax on your first payslip.",
      "choices": {
        "A": {
          "label": "Apply on MyWelfare.ie & Register Job on Revenue myAccount",
          "summary": "Trigger automatic RPN update and full refund on next payroll."
        },
        "B": {
          "label": "Cover Month-1 Rent From Arrival Buffer",
          "summary": "Stay calm while awaiting next-cycle payroll refund."
        },
        "C": {
          "label": "Wait Months Before Creating Revenue myAccount",
          "summary": "Endure repeated 40% emergency deductions unnecessarily."
        }
      }
    },
    "pg": {
      "title": "40% Irish Emergency Tax Hit Before PPSN & Revenue myAccount",
      "description": "You start Dublin job before PPSN come out or before linking your job inside Revenue myAccount—triggering heavy 40% Irish Emergency Tax on first pay.",
      "choices": {
        "A": {
          "label": "Apply on MyWelfare.ie & Register Job on Revenue",
          "summary": "Send RPN tax update quick so next payroll refund overpaid Euro."
        },
        "B": {
          "label": "Use Arrival Cash Cover Month-1 Rent",
          "summary": "Stay calm while waiting for next payroll tax refund."
        },
        "C": {
          "label": "Wait Months Before Opening Revenue myAccount",
          "summary": "Suffer repeated 40% emergency tax deductions unnecessarily."
        }
      }
    }
  },
  "ie_dub_03_dublin_housing_shortage_and_scam_risk": {
    "en": {
      "title": "Acute Dublin Rental Competition & Advance-Deposit Scam Warning",
      "description": "Severe rental scarcity in Dublin forces dozens of applicants per room viewing and fuels fake online listings demanding wire transfers before viewing.",
      "choices": {
        "A": {
          "label": "Extend Temporary Stay & View Every Room In Person",
          "summary": "Never wire deposits unseen; verify RTB registration before paying."
        },
        "B": {
          "label": "Expand Search to Dublin Commuter Rail / Bus Towns",
          "summary": "Trade a longer TFI Leap commute for realistic rent and availability."
        },
        "C": {
          "label": "Wire Deposit to Unverified Online Listing",
          "summary": "High risk of losing full move-in savings to rental fraud."
        }
      }
    },
    "pg": {
      "title": "Tight Dublin House Hunting & Fake Deposit Transfer Scam Alert",
      "description": "Serious housing shortage for Dublin put 20+ people inside one room viewing and bring plenty fake online listings wey dey ask wire transfer unseen.",
      "choices": {
        "A": {
          "label": "Extend Short Stay & Inspect Every House In Person",
          "summary": "Never send deposit before viewing; confirm RTB registration first."
        },
        "B": {
          "label": "Check Dublin Commuter Rail & Bus Towns",
          "summary": "Accept longer TFI Leap commute for realistic rent and room availability."
        },
        "C": {
          "label": "Wire Deposit Sharp-Sharp Without Viewing Room",
          "summary": "High chance to lose whole move-in savings to fake landlord."
        }
      }
    }
  },
  "ie_dub_04_paye_prsi_usc_gross_to_net": {
    "en": {
      "title": "Triple Irish Payroll Deductions: PAYE, PRSI & USC",
      "description": "Your first full Irish payslip deducts three separate statutory charges—Income Tax (PAYE), Pay Related Social Insurance (PRSI), and Universal Social Charge (USC)—making net pay lower than expected.",
      "choices": {
        "A": {
          "label": "Re-Baseline Monthly Budget on Net Take-Home Pay",
          "summary": "Align rent and remittance caps strictly with post-PAYE/PRSI/USC income."
        },
        "B": {
          "label": "Claim All Eligible Revenue Tax Credits Online",
          "summary": "Ensure Personal, Employee, and Rent Tax Credits are applied."
        },
        "C": {
          "label": "Continue Budgeting From Gross Offer Figure",
          "summary": "Run recurring monthly shortfalls."
        }
      }
    },
    "pg": {
      "title": "Triple Irish Payslip Deductions: PAYE, PRSI & USC",
      "description": "Your first full Irish salary slip deduct PAYE Income Tax, PRSI social insurance, and Universal Social Charge (USC)—dropping net pay lower than expected.",
      "choices": {
        "A": {
          "label": "Reset Monthly Budget Strictly on Net Take-Home Pay",
          "summary": "Match rent and Naija support to actual cash after PAYE/PRSI/USC."
        },
        "B": {
          "label": "Claim Every Revenue Tax Credit Online",
          "summary": "Confirm Personal, Employee, and Irish Rent Tax Credit active."
        },
        "C": {
          "label": "Keep Spending Based on Gross Offer Figure",
          "summary": "Run into monthly cash deficit again and again."
        }
      }
    }
  },
  "ie_dub_05_gp_out_of_pocket_and_private_insurance": {
    "en": {
      "title": "Out-of-Pocket Dublin GP Visit Fee Without Medical Card",
      "description": "Unlike the UK NHS where GP visits are free at point of use, most working newcomers and students in Ireland pay out-of-pocket per GP consultation unless they hold a Medical/GP Visit Card or private cover.",
      "choices": {
        "A": {
          "label": "Use University Student Health Centre / Employer Health Plan",
          "summary": "Access subsidized GP consultation or partial insurer rebate."
        },
        "B": {
          "label": "Pay Private GP Fee & Keep Receipt for Med 1 Tax Relief",
          "summary": "Claim 20% Irish health-expense tax relief via Revenue."
        },
        "C": {
          "label": "Delay Seeing a Doctor When Ill",
          "summary": "Risk worsening illness and higher emergency A&E fees."
        }
      }
    },
    "pg": {
      "title": "Pay-Per-Visit Dublin GP Fee When You No Get Medical Card",
      "description": "Unlike UK NHS free GP, most workers and students in Ireland pay out-of-pocket per doctor visit unless you carry GP Visit Card or private cover.",
      "choices": {
        "A": {
          "label": "Use Campus Student Clinic or Employer Health Plan",
          "summary": "Get subsidized GP fee or insurer cash back."
        },
        "B": {
          "label": "Pay Private GP & Keep Receipt for Med 1 Tax Relief",
          "summary": "Reclaim 20% Irish medical tax credit through Revenue."
        },
        "C": {
          "label": "Avoid Doctor Even When Sickness Strong",
          "summary": "Risk illness getting worse and paying higher hospital A&E fee."
        }
      }
    }
  },
  "ie_dub_06_tfi_leap_90min_and_student_card": {
    "en": {
      "title": "TFI Leap Card 90-Minute Fare & Student / Young Adult Discount",
      "description": "Paying cash on Dublin Bus costs significantly more and requires exact coins—switching to a TFI Leap Card (or Student/Young Adult 50%-off Leap Card) cuts daily commute spend sharply.",
      "choices": {
        "A": {
          "label": "Order Student / Young Adult or Adult TFI Leap Card",
          "summary": "Unlock 90-minute transfers and automatic weekly fare caps."
        },
        "B": {
          "label": "Enroll in Employer TaxSaver Commuter Ticket",
          "summary": "Pay monthly/annual transit from gross pre-tax salary."
        },
        "C": {
          "label": "Pay Cash Single Fares on Dublin Bus",
          "summary": "Pay higher fares and forfeit transfer caps."
        }
      }
    },
    "pg": {
      "title": "TFI Leap Card 90-Minute Transfer & 50% Student/Youth Discount",
      "description": "Paying cash coin on Dublin Bus cost way more—getting TFI Leap Card (or Student/Young Adult 50% discount card) slash weekly commute bills.",
      "choices": {
        "A": {
          "label": "Apply Student / Youth or Adult TFI Leap Card",
          "summary": "Unlock 90-minute free transfers and weekly fare cap."
        },
        "B": {
          "label": "Join Employer TaxSaver Commuter Scheme",
          "summary": "Pay monthly transit straight from pre-tax salary."
        },
        "C": {
          "label": "Keep Dropping Cash Singles on Dublin Bus",
          "summary": "Spend extra every trip and miss transfer fare caps."
        }
      }
    }
  },
  "ie_dub_07_stamp2_student_work_hours": {
    "en": {
      "title": "Stamp 2 Student Visa 20-Hour Term Cap vs. 40-Hour Holiday Window",
      "description": "Stamp 2 students in Ireland are restricted to 20 hours/week during academic terms, expanding to 40 hours/week only during June–September and 15 December–15 January.",
      "choices": {
        "A": {
          "label": "Hold Strictly to 20 Hours in Term & Ramp to 40 in Holidays",
          "summary": "Protect Stamp 2 renewal and future Stamp 1G Graduate eligibility."
        },
        "B": {
          "label": "Keep Lean Budget Across Term Months",
          "summary": "Avoid overwork and preserve exam results."
        },
        "C": {
          "label": "Work Cash-in-Hand Beyond 20 Hours",
          "summary": "Jeopardize IRP renewal and legal status in Ireland."
        }
      }
    },
    "pg": {
      "title": "Stamp 2 Student 20-Hr Term Limit vs. 40-Hr Summer/Christmas Window",
      "description": "Stamp 2 students in Ireland get 20 hrs/week limit during lecture terms, opening to 40 hrs/week only June–September and 15 Dec–15 Jan.",
      "choices": {
        "A": {
          "label": "Keep 20 Hrs in Term & Work 40 Hrs Only in Holiday",
          "summary": "Protect Stamp 2 renewal and Stamp 1G Graduate eligibility."
        },
        "B": {
          "label": "Run Lean Budget Across Academic Term Months",
          "summary": "Protect grades and dodge overwork burnout."
        },
        "C": {
          "label": "Work Cash-in-Hand Pass 20 Hours Inside Term",
          "summary": "Put IRP card renewal and Irish stay in serious trouble."
        }
      }
    }
  },
  "ie_dub_08_irish_bank_account_setup": {
    "en": {
      "title": "Irish IBAN Onboarding & Proof-of-Address Friction",
      "description": "Traditional Irish banks (AIB/BOI) require proof of Dublin address and IRP/passport verification, while employers need a SEPA IBAN to process your first Euro payroll.",
      "choices": {
        "A": {
          "label": "Open Regulated Irish Digital Bank (e.g. Revolut IE IBAN)",
          "summary": "Receive Euro salary immediately with an IE IBAN."
        },
        "B": {
          "label": "Use Employer / College Letter at High-Street Branch",
          "summary": "Establish a traditional Irish current account in Month 1."
        },
        "C": {
          "label": "Delay Setting Up Euro IBAN",
          "summary": "Delay first salary credit and pay FX fees on Naira cards."
        }
      }
    },
    "pg": {
      "title": "Irish Bank Account & Proof-of-Address Loop on Arrival",
      "description": "Traditional banks (AIB/BOI) ask Dublin address proof and IRP before opening current account, yet employers need Euro IBAN pay salary.",
      "choices": {
        "A": {
          "label": "Open Regulated Irish Digital Bank (Revolut IE IBAN)",
          "summary": "Start receiving Euro salary sharply with valid IE IBAN."
        },
        "B": {
          "label": "Use Employer / College Letter at High-Street Bank",
          "summary": "Open traditional Irish bank account inside Month 1."
        },
        "C": {
          "label": "Delay Opening Euro IBAN Account",
          "summary": "Hold up first salary credit and pay FX fees on Nigerian cards."
        }
      }
    }
  },
  "ie_dub_09_winter_damp_and_electricity_bills": {
    "en": {
      "title": "Irish Winter Electricity & Gas Bills in Older Dublin Flatshares",
      "description": "Bi-monthly electricity and gas bills jump sharply across damp, windy Dublin winter months, especially in older BER-rated flatshares.",
      "choices": {
        "A": {
          "label": "Switch Supplier Tariff & Submit Actual Meter Readings",
          "summary": "Avoid estimated bi-monthly shocks and lower unit rates."
        },
        "B": {
          "label": "Set Monthly Utility Sinking Fund With Flatmates",
          "summary": "Smooth out large bi-monthly winter invoices."
        },
        "C": {
          "label": "Leave Electric Heaters Running Unmonitored",
          "summary": "Trigger painful bi-monthly winter utility arrears."
        }
      }
    },
    "pg": {
      "title": "Heavy Bi-Monthly Winter Power & Gas Bills Inside Dublin Flatshares",
      "description": "Every-two-month Irish electricity and gas bills jump high across damp windy Dublin winters inside older BER-rated flatshares.",
      "choices": {
        "A": {
          "label": "Switch Tariff Supplier & Send Real Meter Readings",
          "summary": "Dodge inflated estimated bills and lock lower kWh rate."
        },
        "B": {
          "label": "Run Monthly Utility Pot With Your Flatmates",
          "summary": "Spread big two-month winter bill smoothly every month."
        },
        "C": {
          "label": "Leave Electric Heaters On Without Tracking",
          "summary": "Trigger painful bi-monthly utility arrears."
        }
      }
    }
  },
  "ie_dub_10_critical_skills_vs_general_permit_hiring": {
    "en": {
      "title": "Stamp 1G / Critical Skills Employment Permit Screening",
      "description": "Dublin recruiters filter closely for Stamp 1G graduate permissions or Critical Skills Employment Permit eligibility, requiring targeted applications to experienced Irish sponsors.",
      "choices": {
        "A": {
          "label": "Target Multinationals & HSE / Tech Sponsors in Dublin",
          "summary": "Focus on employers familiar with Critical Skills & Stamp 1G rules."
        },
        "B": {
          "label": "Take Interim Retail/Care Role While Interviewing",
          "summary": "Protect EUR runway during longer corporate hiring cycles."
        },
        "C": {
          "label": "Apply Broadly Without Clarifying Work Permission",
          "summary": "Experience avoidable recruiter rejections."
        }
      }
    },
    "pg": {
      "title": "Stamp 1G & Critical Skills Work Permit Check by Dublin Recruiters",
      "description": "Dublin HR teams check closely whether you get Stamp 1G graduate stay or qualify for Critical Skills Permit, rewarding focused applications.",
      "choices": {
        "A": {
          "label": "Focus on Multinationals, HSE & Tech Sponsors",
          "summary": "Target companies used to sponsoring Critical Skills and Stamp 1G."
        },
        "B": {
          "label": "Take Legal Interim Retail/Care Role While Interviewing",
          "summary": "Protect EUR cash buffer during long corporate hiring steps."
        },
        "C": {
          "label": "Send Mass CVs Without Explaining Work Permission",
          "summary": "Collect avoidable recruiter rejections and extend job hunt."
        }
      }
    }
  },
  "ie_dub_11_diaspora_remittance_dublin_lagos": {
    "en": {
      "title": "Family Support Request Back in Nigeria Amid High Dublin Rent",
      "description": "Relatives in Lagos request urgent financial help during a month when Dublin's steep rent already absorbs a large share of your Euro income.",
      "choices": {
        "A": {
          "label": "Send Budgeted Remittance Within Monthly Cap",
          "summary": "Help family while safeguarding Dublin rent and IRP renewal."
        },
        "B": {
          "label": "Send Full Requested Amount Immediately",
          "summary": "Relieve family pressure at high risk to next month's rent."
        },
        "C": {
          "label": "Pool Support Across Diaspora Relatives",
          "summary": "Share responsibility fairly."
        }
      }
    },
    "pg": {
      "title": "Naija Family Support Request Meet Heavy Dublin Rent",
      "description": "Relatives back for Lagos call for urgent Euro assistance during a month when Dublin house rent already chop big share of paycheck.",
      "choices": {
        "A": {
          "label": "Send Capped Amount Strictly Inside Monthly Limit",
          "summary": "Support family cleanly while keeping Dublin rent and IRP safe."
        },
        "B": {
          "label": "Send Full Requested Money Sharp-Sharp",
          "summary": "Relieve home urgently, putting next month rent at high risk."
        },
        "C": {
          "label": "Coordinate Group Support With Siblings",
          "summary": "Split home bill fairly across diaspora family."
        }
      }
    }
  },
  "ie_dub_12_dublin_rain_and_community_belonging": {
    "en": {
      "title": "Persistent Dublin Rain & Housing-Search Fatigue",
      "description": "Weeks of Atlantic rain, crowded room viewings, and missing Lagos warmth wear down your resilience—until you tap into Ireland's welcoming Nigerian diaspora communities.",
      "choices": {
        "A": {
          "label": "Connect With Nigerian-Irish Networks & Moore Street Markets",
          "summary": "Find familiar groceries, warm referrals, and supportive peers."
        },
        "B": {
          "label": "Take Free Coastal DART Walk / Campus Club Events",
          "summary": "Reset mentally without straining EUR cashflow."
        },
        "C": {
          "label": "Withdraw Solo in Shared Room",
          "summary": "Let isolation and stress mount."
        }
      }
    },
    "pg": {
      "title": "Nonstop Dublin Rain & Crowded House-Viewing Fatigue",
      "description": "Weeks of Atlantic drizzle and house-viewing queues drain strength—until you find Ireland's welcoming Nigerian diaspora and Moore Street.",
      "choices": {
        "A": {
          "label": "Link Nigerian-Irish Circles & Moore Street Shops",
          "summary": "Get Naija food staples, warm housing leads, and good company."
        },
        "B": {
          "label": "Clear Head With Coastal DART Walk / Campus Clubs",
          "summary": "Recharge spirit cleanly without straining EUR savings."
        },
        "C": {
          "label": "Lock Yourself Solo Inside Shared Room",
          "summary": "Allow isolation and mental stress build quietly."
        }
      }
    }
  },
  "ie_dub_13_revenue_refund_and_rent_tax_credit": {
    "en": {
      "title": "Irish Rent Tax Credit & Emergency Tax Refund via Revenue myAccount",
      "description": "Filing your Revenue myAccount statement claims the statutory Irish Rent Tax Credit (for RTB-registered tenancies) and refunds any prior Emergency Tax overpayment.",
      "choices": {
        "A": {
          "label": "Claim Rent Tax Credit & Emergency Tax Refund Online",
          "summary": "Receive direct bank refund from Revenue."
        },
        "B": {
          "label": "Also Claim 20% Med 1 Relief on GP Receipts",
          "summary": "Recover part of out-of-pocket Dublin GP fees."
        },
        "C": {
          "label": "Ring-Fence Refund for Next Year's €300 IRP Renewal",
          "summary": "Eliminate next-year immigration fee stress."
        }
      }
    },
    "pg": {
      "title": "Irish Rent Tax Credit & Emergency Tax Refund via Revenue",
      "description": "Updating Revenue myAccount claim the statutory Irish Rent Tax Credit (for RTB-registered flats) plus refund earlier Emergency Tax cut.",
      "choices": {
        "A": {
          "label": "Claim Irish Rent & Emergency Tax Refund Online",
          "summary": "Collect direct bank transfer refund from Revenue."
        },
        "B": {
          "label": "Upload GP Receipts for 20% Med 1 Tax Relief Too",
          "summary": "Recover part of cash spent on Dublin doctor visits."
        },
        "C": {
          "label": "Save Refund Specifically for €300 IRP Renewal",
          "summary": "Remove next-year visa renewal fee headache completely."
        }
      }
    }
  },
  "ie_dub_14_dublin_multinational_offer": {
    "en": {
      "title": "Dublin Tech / Pharma / Healthcare Permanent Offer With Private Health Cover",
      "description": "You secure a permanent Dublin role with strong Euro salary plus employer-paid private health insurance (VHI/Laya/Irish Life) and pension matching.",
      "choices": {
        "A": {
          "label": "Accept Offer & Build 3-Month Dublin Emergency Fund",
          "summary": "Turn high-rent vulnerability into solvency."
        },
        "B": {
          "label": "Enroll in Employer TaxSaver Leap Ticket",
          "summary": "Reduce taxable income while cutting commute costs."
        },
        "C": {
          "label": "Upgrade Immediately to Solo City-Centre Apartment",
          "summary": "Lift comfort while absorbing much higher rent."
        }
      }
    },
    "pg": {
      "title": "Dublin Tech / Pharma / Healthcare Offer With Private Medical Cover",
      "description": "You secure permanent Dublin contract with solid Euro pay, employer VHI/Laya private health plan, and pension matching.",
      "choices": {
        "A": {
          "label": "Accept Job & Build 3-Month Dublin Cushion Fast",
          "summary": "Turn Dublin high-rent vulnerability into strong stability."
        },
        "B": {
          "label": "Join Employer TaxSaver Leap Card Plan",
          "summary": "Save income tax while slashing commute spending."
        },
        "C": {
          "label": "Rent Solo City-Centre Apartment Immediately",
          "summary": "Enjoy full privacy, though fixed monthly burn go jump sharply."
        }
      }
    }
  },
  "ie_dub_15_summer_40hr_earnings_boost": {
    "en": {
      "title": "Stamp 2 Summer 40-Hour Window Boosts Student Runway",
      "description": "June arrives and Ireland's Stamp 2 rules legally open 40-hour work weeks through September, letting you double weekly hours and rebuild your Euro savings buffer.",
      "choices": {
        "A": {
          "label": "Work Full 40 Hours & Bank Surplus for Autumn Term",
          "summary": "Pre-fund next semester's rent and winter bills."
        },
        "B": {
          "label": "Work 32–35 Hours to Protect Rest & Thesis Progress",
          "summary": "Balance income recovery with academic wellbeing."
        },
        "C": {
          "label": "Spend Summer Surplus on Leisure Travel",
          "summary": "Enjoy Europe now but face tight winter runway."
        }
      }
    },
    "pg": {
      "title": "Stamp 2 Summer 40-Hour Window Boosts Student Cash Reserve",
      "description": "June arrive and Irish Stamp 2 rules legally open 40-hour weeks till September, letting you double shifts and rebuild EUR runway.",
      "choices": {
        "A": {
          "label": "Work Full 40 Hours & Save Surplus for Autumn",
          "summary": "Pre-fund next semester rent and winter power bills."
        },
        "B": {
          "label": "Work 32–35 Hours to Guard Thesis & Rest",
          "summary": "Grow income cleanly without burning out before exams."
        },
        "C": {
          "label": "Spend Summer Cash on European Trips",
          "summary": "Enjoy summer well, though winter cash buffer go stay thin."
        }
      }
    }
  },
  "ie_dub_16_dublin_college_exam_attendance_85": {
    "en": {
      "title": "Irish Stamp 2 85% Attendance Mandate vs. Shift Income",
      "description": "Your Dublin college reminds Stamp 2 students that ISD requires at least 85% class attendance and exam progression for IRP renewal—limiting how many weekday shifts you can take.",
      "choices": {
        "A": {
          "label": "Protect 85%+ Attendance & Work Weekend Shifts Only",
          "summary": "Guarantee smooth Stamp 2 renewal and Stamp 1G pathway."
        },
        "B": {
          "label": "Swap Weekday Roster With Coworkers Before Deadlines",
          "summary": "Keep both attendance and 20-hour pay intact."
        },
        "C": {
          "label": "Skip Lectures for Extra Shifts",
          "summary": "Risk college warning letter to ISD Immigration."
        }
      }
    },
    "pg": {
      "title": "Irish Stamp 2 Mandatory 85% Class Attendance vs. Shift Money",
      "description": "Your Dublin school remind Stamp 2 students say ISD require at least 85% attendance and exam passes for IRP renewal—capping weekday shift flexibility.",
      "choices": {
        "A": {
          "label": "Guard 85%+ Attendance & Work Weekend Shifts Only",
          "summary": "Keep Stamp 2 renewal and Stamp 1G route spotless."
        },
        "B": {
          "label": "Swap Weekday Shifts With Coworkers Early",
          "summary": "Keep class record and 20-hour pay balanced cleanly."
        },
        "C": {
          "label": "Skip Classes Go Chase Extra Shifts",
          "summary": "Risk school reporting poor attendance to ISD Immigration."
        }
      }
    }
  },
  "ie_dub_17_student_private_medical_renewal": {
    "en": {
      "title": "Mandatory Student Medical Insurance & Annual €300 IRP Renewal Prep",
      "description": "Renewing your Irish Stamp 2 residence permission requires both proof of active private medical insurance and the €300 IRP registration fee.",
      "choices": {
        "A": {
          "label": "Renew Student Policy & Book ISD Online Renewal Early",
          "summary": "Keep Irish residency continuous with zero last-minute stress."
        },
        "B": {
          "label": "Compare Accredited Student Medical Insurers for Best Rate",
          "summary": "Trim annual premium while meeting ISD minimum cover."
        },
        "C": {
          "label": "Wait Until Final Week Before IRP Expiry",
          "summary": "Risk document rejection and temporary work-permission gap."
        }
      }
    },
    "pg": {
      "title": "Student Private Medical Insurance & Annual €300 IRP Renewal",
      "description": "Renewing Irish Stamp 2 residence stay need both active private student medical cover and the €300 statutory IRP fee.",
      "choices": {
        "A": {
          "label": "Renew Policy & Submit ISD Online Renewal Early",
          "summary": "Keep Irish stay continuous with zero deadline panic."
        },
        "B": {
          "label": "Compare Accredited Student Medical Plans",
          "summary": "Cut annual premium while meeting ISD minimum cover."
        },
        "C": {
          "label": "Wait Till Final Week Before IRP Expire",
          "summary": "Risk rejected paperwork and temporary work pause."
        }
      }
    }
  },
  "ie_dub_18_stamp1g_clock_irish_market": {
    "en": {
      "title": "Stamp 1G Graduate Clock vs. Multi-Round Dublin Corporate Hiring",
      "description": "Months tick down on your Stamp 1G permission while Dublin multinationals run 4-stage interview loops and monthly shared-room rent keeps biting.",
      "choices": {
        "A": {
          "label": "Run Structured Weekly Referrals Across Silicon Docks & Pharma",
          "summary": "Accelerate callbacks with warm Irish employee referrals."
        },
        "B": {
          "label": "Pay for Irish CV Review & Interview Coaching",
          "summary": "Sharpen conversion rate for Critical Skills roles."
        },
        "C": {
          "label": "Apply Sporadically While Waiting on One Company",
          "summary": "Burn precious Stamp 1G months and EUR rent runway."
        }
      }
    },
    "pg": {
      "title": "Stamp 1G Graduate Clock vs. Long Dublin Corporate Interviews",
      "description": "Months dey move on your Stamp 1G graduate stay while Dublin multinationals run 4-stage interviews and steep room rent keep debiting.",
      "choices": {
        "A": {
          "label": "Push Weekly Employee Referrals Across Silicon Docks",
          "summary": "Speed up interview callbacks through warm Irish networks."
        },
        "B": {
          "label": "Pay for Irish CV Tuning & Interview Coaching",
          "summary": "Boost conversion rate for Critical Skills sponsored roles."
        },
        "C": {
          "label": "Apply Slowly Waiting on Only One Company",
          "summary": "Burn precious Stamp 1G months and Euro savings."
        }
      }
    }
  },
  "ie_dub_19_dublin_temp_agency_hours_dip": {
    "en": {
      "title": "Dublin Relief Agency Hours Dip While Room Rent Stays High",
      "description": "Your healthcare/hospitality relief agency schedules fewer shifts during a quiet fortnight in Dublin, forcing you to cover steep Euro rent from savings.",
      "choices": {
        "A": {
          "label": "Sign Up With Second Accredited Dublin Agency Immediately",
          "summary": "Keep weekly shift hours steady across care/retail."
        },
        "B": {
          "label": "Draw From EUR Buffer & Push Full-Time Interviews",
          "summary": "Protect energy for salaried Critical Skills offers."
        },
        "C": {
          "label": "Fall Behind on Shared-House Utility Split",
          "summary": "Trigger flatmate friction and landlord tension."
        }
      }
    },
    "pg": {
      "title": "Dublin Relief Agency Hours Drop While Room Rent Stay High",
      "description": "Your care or hospitality relief agency cut weekly hours during quiet Dublin fortnight, forcing steep shared-room rent onto savings.",
      "choices": {
        "A": {
          "label": "Join Second Accredited Dublin Agency Sharp-Sharp",
          "summary": "Keep weekly Euro shift hours steady across care/retail."
        },
        "B": {
          "label": "Draw From EUR Buffer & Push Salaried Interviews",
          "summary": "Guard strength to close permanent Critical Skills offer."
        },
        "C": {
          "label": "Delay Paying Shared-House Utility Split",
          "summary": "Trigger flatmate tension and landlord wahala."
        }
      }
    }
  },
  "ie_dub_20_critical_skills_12month_tie": {
    "en": {
      "title": "Critical Skills Permit Probation & Initial Employer Tie",
      "description": "On a Critical Skills Employment Permit in Dublin, you are generally expected to stay with your sponsoring employer for the initial statutory period—making clearing 6-month probation top priority.",
      "choices": {
        "A": {
          "label": "Align Clear 6-Month Probation Milestones With Your Manager",
          "summary": "Clear probation cleanly and stay on track for Stamp 4."
        },
        "B": {
          "label": "Invest in Role-Specific Certification for Fast Ramp-Up",
          "summary": "Spend modest EUR once to stand out in Dublin office."
        },
        "C": {
          "label": "Overwork Silently Without Flagging Blockers",
          "summary": "Raise burnout strain during your first Irish winter."
        }
      }
    },
    "pg": {
      "title": "Critical Skills Permit Probation & Initial Sponsor Tie",
      "description": "On Irish Critical Skills Permit in Dublin, you normally stay with sponsoring company through initial period—making 6-month probation top focus.",
      "choices": {
        "A": {
          "label": "Set Clear 6-Month Probation Targets With Manager",
          "summary": "Pass probation cleanly and stay right on Stamp 4 track."
        },
        "B": {
          "label": "Take Role Certification to Ramp Fast",
          "summary": "Spend modest Euro once to shine inside Dublin team."
        },
        "C": {
          "label": "Overwork Quietly Without Raising Blockers",
          "summary": "Push stress high through your first damp Irish winter."
        }
      }
    }
  },
  "ie_dub_21_irish_prsi_pension_bik_setup": {
    "en": {
      "title": "Irish Benefit-in-Kind (BIK) Tax on Employer Private Health Plan",
      "description": "Your Dublin multinational pays for VHI/Laya private health insurance—a great perk, until you notice Irish Revenue taxes the policy value as Benefit-in-Kind (BIK) on your monthly payslip.",
      "choices": {
        "A": {
          "label": "Claim Medical Insurance Tax Relief on Revenue myAccount",
          "summary": "Offset part of BIK cleanly while keeping full private hospital cover."
        },
        "B": {
          "label": "Keep Full Plan & Adjust Monthly Budget for Small BIK Tax",
          "summary": "Protect against Dublin out-of-pocket GP and specialist fees."
        },
        "C": {
          "label": "Drop Employer Health Cover to Save Small BIK Tax",
          "summary": "Expose yourself to full private clinic bills later."
        }
      }
    },
    "pg": {
      "title": "Irish Benefit-in-Kind (BIK) Tax on Company Private Health Plan",
      "description": "Your Dublin employer pay VHI/Laya health cover—sweet perk, until you see Irish Revenue deduct small Benefit-in-Kind (BIK) tax on monthly payslip.",
      "choices": {
        "A": {
          "label": "Claim Medical Insurance Tax Relief on Revenue",
          "summary": "Recover part of BIK cleanly while keeping private hospital cover."
        },
        "B": {
          "label": "Keep Full Plan & Budget Small Monthly BIK Tax",
          "summary": "Stay shielded from out-of-pocket Dublin GP and clinic fees."
        },
        "C": {
          "label": "Drop Company Health Plan to Save Small BIK Tax",
          "summary": "Expose yourself to heavy private medical bills later."
        }
      }
    }
  },
  "au_syd_01_tfn_top_rate_withholding": {
    "en": {
      "title": "Missing ATO Tax File Number (TFN) Triggers Top Marginal Withholding",
      "description": "Starting your first Sydney job before quoting your ATO Tax File Number on your TFN Declaration causes your employer to withhold tax at Australia's top marginal rate (47%).",
      "choices": {
        "A": {
          "label": "Apply Free Online via ATO on Arrival Week",
          "summary": "Submit TFN receipt to HR within 28 days so standard PAYG applies."
        },
        "B": {
          "label": "Absorb Temporary Withholding & Claim July ATO Refund",
          "summary": "Bridge Month-1 bills from AUD buffer until tax return."
        },
        "C": {
          "label": "Delay TFN Application for Months",
          "summary": "Lose nearly half of gross wages temporarily."
        }
      }
    },
    "pg": {
      "title": "No ATO Tax File Number (TFN) Trigger 47% Top Tax Withholding",
      "description": "Starting first Sydney job before giving employer your ATO Tax File Number make dem withhold pay at Australia highest 47% marginal tax rate.",
      "choices": {
        "A": {
          "label": "Apply Free Online via ATO First Week",
          "summary": "Give HR your TFN within 28 days so normal PAYG tax rate apply."
        },
        "B": {
          "label": "Manage Month-1 With AUD Reserve & Reclaim July",
          "summary": "Wait for post-30 June ATO tax refund to return overpaid deductions."
        },
        "C": {
          "label": "Postpone TFN Registration for Months",
          "summary": "Lose almost half your gross pay temporarily every fortnight."
        }
      }
    }
  },
  "au_syd_02_weekly_rent_and_nsw_rbo_bond": {
    "en": {
      "title": "Sydney Weekly Rent Quotes & 4-Week NSW Rental Bond Crunch",
      "description": "Sydney landlords advertise rent per WEEK rather than per month—moving into a flat requires 4 weeks' bond lodged via NSW Rental Bonds Online plus 2 weeks' rent in advance.",
      "choices": {
        "A": {
          "label": "Lodge Bond Directly Through NSW Rental Bonds Online",
          "summary": "Protect refund rights and verify weekly-to-monthly math before signing."
        },
        "B": {
          "label": "Start in Western Sydney / Parramatta Sharehouse",
          "summary": "Cut weekly rent substantially while staying on Sydney Trains."
        },
        "C": {
          "label": "Transfer Cash Bond Directly to Unverified Subletter",
          "summary": "Risk losing bond without NSW Fair Trading protection."
        }
      }
    },
    "pg": {
      "title": "Sydney Weekly Rent Pricing & 4-Week NSW Bond Squeeze",
      "description": "Sydney landlords quote rent PER WEEK instead of monthly—moving in require 4-week bond lodged inside NSW Rental Bonds Online plus 2 weeks advance.",
      "choices": {
        "A": {
          "label": "Lodge Bond Directly on NSW Rental Bonds Online",
          "summary": "Verify weekly-to-monthly math and protect full bond refund."
        },
        "B": {
          "label": "Start Inside Western Sydney / Parramatta Sharehouse",
          "summary": "Drop weekly rent heavy while staying right on Sydney Trains."
        },
        "C": {
          "label": "Hand Cash Bond Straight to Unverified Subletter",
          "summary": "Risk losing whole bond without NSW Fair Trading cover."
        }
      }
    }
  },
  "au_syd_03_no_medicare_oshc_ovhc_gap": {
    "en": {
      "title": "No Nigeria–Australia Medicare RHCA: Mandatory OSHC/OVHC & Gap Fees",
      "description": "Because Nigeria has no Reciprocal Health Care Agreement with Australia, temporary visa holders cannot enroll in Medicare and must maintain private OSHC/OVHC—which still carries specialist gap fees.",
      "choices": {
        "A": {
          "label": "Book Direct-Billing OSHC/OVHC Partner GP Clinic",
          "summary": "Minimize upfront cash outlay and claim gap cleanly."
        },
        "B": {
          "label": "Pay Private Specialist & Submit Insurer Claim Online",
          "summary": "Receive faster care while awaiting partial rebate."
        },
        "C": {
          "label": "Let OVHC/OSHC Lapse to Save Premiums",
          "summary": "Breach visa condition 8501 and risk massive hospital debt."
        }
      }
    },
    "pg": {
      "title": "No Nigeria–Australia Medicare Agreement: OSHC/OVHC & Gap Bills",
      "description": "Because Nigeria no get reciprocal health pact with Australia, temporary visa holders no qualify for Medicare and gats keep OSHC/OVHC—plus specialist gap fees.",
      "choices": {
        "A": {
          "label": "Visit Direct-Billing OSHC/OVHC Partner Clinic",
          "summary": "Keep out-of-pocket cash tiny and claim insurer portion cleanly."
        },
        "B": {
          "label": "Pay Specialist Upfront & Claim Rebate Online",
          "summary": "Get faster appointment while waiting partial insurer payout."
        },
        "C": {
          "label": "Let OVHC/OSHC Expire to Save Premium",
          "summary": "Break visa condition 8501 and risk massive hospital debt."
        }
      }
    }
  },
  "au_syd_04_opal_weekly_fare_cap": {
    "en": {
      "title": "Sydney Opal Card Weekly Cap & Off-Peak Train Commuting",
      "description": "Commuting across Greater Sydney (e.g. Parramatta/Liverpool to CBD) on Sydney Trains, Metro, and buses adds up unless you leverage Opal weekly caps and off-peak discounts.",
      "choices": {
        "A": {
          "label": "Use Same Contactless Card / Opal to Trigger Weekly Cap",
          "summary": "Never pay above the statutory NSW weekly transit cap."
        },
        "B": {
          "label": "Shift Commutes to Off-Peak Windows Where Possible",
          "summary": "Capture 30% off-peak Sydney Trains/Metro fare savings."
        },
        "C": {
          "label": "Switch Cards Mid-Week or Take Frequent Ubers",
          "summary": "Forfeit Opal weekly cap and inflate transport burn."
        }
      }
    },
    "pg": {
      "title": "Sydney Opal Card Weekly Cap & Off-Peak Train Savings",
      "description": "Moving from Parramatta/Liverpool into CBD on Sydney Trains and Metro stack up unless you lock Opal weekly fare cap and off-peak discounts.",
      "choices": {
        "A": {
          "label": "Use One Same Opal / Card to Trigger Weekly Cap",
          "summary": "Stop paying once you hit NSW statutory weekly cap."
        },
        "B": {
          "label": "Travel Inside Off-Peak Hours Whenever Possible",
          "summary": "Save 30% on Sydney Trains and Metro fares legally."
        },
        "C": {
          "label": "Swap Cards Mid-Week or Ride Ubers Often",
          "summary": "Lose weekly Opal cap and push transport spend way up."
        }
      }
    }
  },
  "au_syd_05_student_48hr_fortnight_cap": {
    "en": {
      "title": "Subclass 500 Student Visa 48-Hour Fortnightly Work Cap",
      "description": "During study sessions, Australia limits Subclass 500 international students to 48 hours of work per fortnight—requiring careful roster tracking across hospitality, retail, and aged-care shifts.",
      "choices": {
        "A": {
          "label": "Track Fortnightly Hours Strictly Under 48 Hours",
          "summary": "Keep Subclass 500 visa 100% compliant and focus on higher-paid weekend shifts."
        },
        "B": {
          "label": "Pick Up Full-Time Hours During Official Semester Breaks",
          "summary": "Legally boost AUD runway when university is out of session."
        },
        "C": {
          "label": "Accept Cash Shifts Above 48 Hours/Fortnight",
          "summary": "Risk visa cancellation and employer wage exploitation."
        }
      }
    },
    "pg": {
      "title": "Subclass 500 Student Visa 48-Hour Fortnight Work Cap",
      "description": "During school terms, Australia limit Subclass 500 students strictly to 48 hours every two weeks—requiring tight roster tracking across shifts.",
      "choices": {
        "A": {
          "label": "Track Every Fortnight Strictly Under 48 Hours",
          "summary": "Keep visa 100% safe and chase higher-paying weekend hours."
        },
        "B": {
          "label": "Work Full-Time During Official Semester Holidays",
          "summary": "Stack AUD legally when university dey on official break."
        },
        "C": {
          "label": "Take Cash Shifts Above 48 Hrs/Fortnight",
          "summary": "Risk visa cancellation and boss underpaying you."
        }
      }
    }
  },
  "au_syd_06_fair_work_underpayment_check": {
    "en": {
      "title": "Casual Shift Wage & Sunday Penalty Rate Check (Fair Work)",
      "description": "A casual Sydney hospitality or warehouse supervisor offers a flat 'cash rate' below Australia's statutory casual loading and Sunday penalty rates.",
      "choices": {
        "A": {
          "label": "Check Fair Work Pay Calculator & Insist on Legal Payroll",
          "summary": "Ensure statutory award rate, weekend penalties, and Superannuation."
        },
        "B": {
          "label": "Move to a Compliant Corporate / Aged-Care Employer",
          "summary": "Earn full legal Sunday penalty rates safely."
        },
        "C": {
          "label": "Accept Below-Award Cash Rate Silently",
          "summary": "Lose substantial lawful wages and Super contributions."
        }
      }
    },
    "pg": {
      "title": "Fair Work Casual Rate & Sunday Penalty Pay Verification",
      "description": "Casual hospitality or warehouse supervisor offer flat 'cash rate' way under Australia legal casual loading and Sunday penalty wages.",
      "choices": {
        "A": {
          "label": "Check Fair Work Calculator & Insist Legal Payroll",
          "summary": "Collect full legal hourly rate, Sunday penalty pay, and Super."
        },
        "B": {
          "label": "Move to Compliant Corporate / Aged-Care Employer",
          "summary": "Earn genuine Australian penalty rates safely on payroll."
        },
        "C": {
          "label": "Accept Underpaid Cash Rate Quietly",
          "summary": "Lose plenty rightful wages and retirement Super contributions."
        }
      }
    }
  },
  "au_syd_07_superannuation_fund_selection": {
    "en": {
      "title": "Superannuation Fund Onboarding & Avoiding Duplicate Fee Erosion",
      "description": "When starting work in Sydney, your employer must contribute Superannuation on top of wages—failing to nominate one fund across multiple casual jobs creates duplicate fee-draining accounts.",
      "choices": {
        "A": {
          "label": "Choose One Low-Fee Industry Super Fund & Link to myGov",
          "summary": "Give the same Super details to every employer to protect retirement balance."
        },
        "B": {
          "label": "Use Employer Default Fund Initially & Consolidate Later",
          "summary": "Quick onboarding with minor admin follow-up."
        },
        "C": {
          "label": "Open Separate Default Funds at Each Casual Job",
          "summary": "Let multiple account fees eat your Super balance."
        }
      }
    },
    "pg": {
      "title": "Superannuation Setup & Stopping Multiple-Account Fee Drain",
      "description": "Australian employers pay Superannuation on top wages—giving different casual jobs new default funds split your money and charge double fees.",
      "choices": {
        "A": {
          "label": "Pick One Low-Fee Industry Super Fund on myGov",
          "summary": "Give same Super fund to every job make account fees stay low."
        },
        "B": {
          "label": "Start With Default Fund & Merge Later on myGov",
          "summary": "Fast job start with small follow-up cleanup."
        },
        "C": {
          "label": "Open New Default Account at Every Casual Job",
          "summary": "Allow multiple admin fees chop your retirement balance."
        }
      }
    }
  },
  "au_syd_08_australian_local_references_hurdle": {
    "en": {
      "title": "Sydney Corporate Hiring Requires Local References & Skills Assessment",
      "description": "Applying for mid-level corporate, engineering, or nursing roles in Sydney stalls until you build Australian referees or complete AHPRA/Engineers Australia skills assessments.",
      "choices": {
        "A": {
          "label": "Take Contract / Temp Agency Role to Build Local Referees",
          "summary": "Earn AUD immediately while establishing Australian references."
        },
        "B": {
          "label": "Join Sydney Nigerian Professionals & Industry Meetups",
          "summary": "Unlock warm referrals across CBD and Parramatta."
        },
        "C": {
          "label": "Apply Cold Online Without Local Referees",
          "summary": "Extend unemployment gap and cash burn."
        }
      }
    },
    "pg": {
      "title": "Sydney Hiring Ask Local Referees & Australian Skills Check",
      "description": "Landing mid-level office, engineering, or nursing jobs in Sydney stall until you get Australian referees or pass AHPRA/Engineers Australia check.",
      "choices": {
        "A": {
          "label": "Start With Contract/Temp Role Build Local Referees",
          "summary": "Earn steady AUD today while locking Australian job references."
        },
        "B": {
          "label": "Join Sydney Naija Professionals & Trade Meetups",
          "summary": "Open warm referrals across Sydney CBD and Parramatta."
        },
        "C": {
          "label": "Keep Sending Cold Applications Without Referees",
          "summary": "Drag out job-hunt months and drain AUD runway."
        }
      }
    }
  },
  "au_syd_09_sydney_rental_inspection_queue": {
    "en": {
      "title": "Competitive Saturday Open-Home Inspections & Temporary Stay Overrun",
      "description": "Tight Sydney vacancy rates turn Saturday open-home inspections into queues of 20+ applicants, extending your initial temporary accommodation while waiting for lease approval.",
      "choices": {
        "A": {
          "label": "Prepare Complete 100-Point ID & Payslip Pack Before Inspecting",
          "summary": "Apply digitally within minutes of inspection to win approval faster."
        },
        "B": {
          "label": "Broaden Suburb Radius Along Train Corridors",
          "summary": "Target Blacktown, Strathfield, or Auburn for faster approval and lower rent."
        },
        "C": {
          "label": "Offer Above Asking Rent to Beat Crowd",
          "summary": "Secure unit quickly at higher permanent weekly burn."
        }
      }
    },
    "pg": {
      "title": "Saturday Open-Home Inspection Queues & Extended Short-Stay",
      "description": "Low Sydney vacancy turn Saturday inspections into queues of 20+ renters, stretching hotel/Airbnb spend while waiting lease approval.",
      "choices": {
        "A": {
          "label": "Ready 100-Point ID & Payslip Pack Before Viewing",
          "summary": "Submit digital application straight from inspection to win faster."
        },
        "B": {
          "label": "Widen Search to Blacktown, Strathfield, or Auburn",
          "summary": "Lower weekly rent and secure flat faster on train line."
        },
        "C": {
          "label": "Bid Above Listed Weekly Rent to Beat Crowd",
          "summary": "Win unit fast, though higher weekly burn go stay permanent."
        }
      }
    }
  },
  "au_syd_10_sydney_cost_of_groceries_and_power": {
    "en": {
      "title": "Quarterly Australian Utility Bills & Supermarket Price Inflation",
      "description": "Sydney electricity/gas bills arrive quarterly (rather than monthly), creating lumpy cash hits alongside high supermarket prices if you shop convenience stores.",
      "choices": {
        "A": {
          "label": "Compare Plans on Energy Made Easy & Shop Aldi/Paddy's Markets",
          "summary": "Trim both quarterly utility tariffs and weekly grocery spend."
        },
        "B": {
          "label": "Set Monthly Utility Sinking Fund for Quarterly Bills",
          "summary": "Smooth lumpy 3-month invoices cleanly."
        },
        "C": {
          "label": "Pay Quarterly Bills Late Without Comparing Tariffs",
          "summary": "Absorb peak standing-offer rates."
        }
      }
    },
    "pg": {
      "title": "Quarterly Australian Energy Bills & Supermarket Price Pinch",
      "description": "Sydney power and gas bills arrive every 3 months (instead of monthly), hitting hard alongside pricey convenience groceries.",
      "choices": {
        "A": {
          "label": "Compare Tariffs on Energy Made Easy & Shop Aldi",
          "summary": "Cut power plan rate and shop fresh at Paddy's Markets / Aldi."
        },
        "B": {
          "label": "Keep Monthly Utility Pot for 3-Month Bills",
          "summary": "Set aside light money monthly so quarterly invoice no shock you."
        },
        "C": {
          "label": "Pay Late Standing-Offer Bills Without Checking",
          "summary": "Absorb expensive default energy rates."
        }
      }
    }
  },
  "au_syd_11_diaspora_remittance_aud_ngn": {
    "en": {
      "title": "Time-Zone Distance & Family Support Request Back in Lagos",
      "description": "With a 9–11 hour time difference from Lagos, an overnight WhatsApp family emergency requests AUD support right before your fortnightly Sydney rent debit.",
      "choices": {
        "A": {
          "label": "Send Budgeted Support After Securing Fortnightly Rent",
          "summary": "Balance family responsibility with Sydney housing stability."
        },
        "B": {
          "label": "Send Full Requested Amount Immediately",
          "summary": "Relieve home urgency while tightening personal AUD runway."
        },
        "C": {
          "label": "Coordinate Split Remittance With Relatives",
          "summary": "Share support sustainably."
        }
      }
    },
    "pg": {
      "title": "9–11 Hour Time Difference & Urgent Lagos Family Support",
      "description": "Overnight WhatsApp call from home request AUD help right before your fortnightly Sydney rent debit leave account.",
      "choices": {
        "A": {
          "label": "Protect Fortnightly Rent First & Send Budgeted Help",
          "summary": "Keep Sydney roof steady while still helping family back home."
        },
        "B": {
          "label": "Send Full Requested Money Sharp-Sharp",
          "summary": "Ease home stress fast, though personal AUD cushion go drop."
        },
        "C": {
          "label": "Split Remittance With Other Relatives",
          "summary": "Share responsibility sustainably across family."
        }
      }
    }
  },
  "au_syd_12_distance_homesickness_sydney": {
    "en": {
      "title": "24-Hour Flight Distance & First-Year Homesickness in Sydney",
      "description": "The sheer distance and high cost of flights back to Lagos make missing family milestones hit harder during your first year in Australia.",
      "choices": {
        "A": {
          "label": "Connect With Nigerian-Australian Community & Markets",
          "summary": "Build local kinship, church/social ties, and familiar food access."
        },
        "B": {
          "label": "Use Free Coastal Walks & Scheduled Lagos Video Calls",
          "summary": "Manage the 9–11 hour time difference intentionally."
        },
        "C": {
          "label": "Isolate & Overwork Weekend Shifts",
          "summary": "Increase burnout risk despite extra pay."
        }
      }
    },
    "pg": {
      "title": "24-Hour Flight Distance & Year-1 Sydney Homesickness",
      "description": "Sheer distance and costly flights back to Lagos make missing birthdays and family moments hit hard during Year 1 in Australia.",
      "choices": {
        "A": {
          "label": "Plug Into Nigerian-Australian Circles & Afro Shops",
          "summary": "Build local fellowship, church/community ties, and Naija food access."
        },
        "B": {
          "label": "Enjoy Free Coastal Walks & Planned Lagos Calls",
          "summary": "Navigate 9–11 hr time difference thoughtfully without extra cost."
        },
        "C": {
          "label": "Work Yourself Solo Every Weekend Shift",
          "summary": "Add extra AUD, though fatigue and burnout go climb sharp-sharp."
        }
      }
    }
  },
  "au_syd_13_ato_july_tax_refund": {
    "en": {
      "title": "ATO Financial-Year Tax Refund (Post-30 June Lodgement)",
      "description": "Lodging your Australian tax return via myGov/ATO after 30 June refunds excess PAYG tax withheld during your partial arrival year (or prior no-TFN withholding).",
      "choices": {
        "A": {
          "label": "Lodge Free via myTax on myGov & Bank Full Refund",
          "summary": "Reclaim over-withheld tax cleanly with zero agent fee."
        },
        "B": {
          "label": "Use Registered Tax Agent for Complex Work Deductions",
          "summary": "Deduct eligible uniform/tool/work-from-home expenses accurately."
        },
        "C": {
          "label": "Apply Refund to Next Year's OSHC/OVHC Renewal",
          "summary": "Eliminate upcoming insurance lump-sum stress."
        }
      }
    },
    "pg": {
      "title": "Post-30 June ATO Tax Refund Drop via myGov",
      "description": "Lodging your Australian tax return via myGov/ATO after June 30 return excess PAYG tax from arrival year or earlier no-TFN deduction.",
      "choices": {
        "A": {
          "label": "Lodge Free on myTax (myGov) & Bank Full Refund",
          "summary": "Reclaim overpaid tax straight without paying agent fee."
        },
        "B": {
          "label": "Use Registered Tax Agent for Work Deductions",
          "summary": "Claim uniform, tools, and home-office tax deductions cleanly."
        },
        "C": {
          "label": "Ring-Fence Refund for Next Year OSHC/OVHC Renewal",
          "summary": "Remove big upcoming insurance renewal headache."
        }
      }
    }
  },
  "au_syd_14_sunday_penalty_or_permanent_role": {
    "en": {
      "title": "Permanent Sydney Contract or High-Rate Weekend Penalty Shifts",
      "description": "Converting from casual shifts to a permanent salaried role (or securing lawful Sunday/public-holiday penalty-rate shifts) markedly strengthens your monthly AUD income.",
      "choices": {
        "A": {
          "label": "Accept Permanent Role With Paid Annual & Sick Leave",
          "summary": "Gain predictable salary plus 4 weeks statutory paid leave."
        },
        "B": {
          "label": "Target Lawful Sunday Shifts Within 48-Hr Student Cap",
          "summary": "Maximize income per hour without breaching visa rules."
        },
        "C": {
          "label": "Save Income Uplift Straight Into 3-Month AUD Buffer",
          "summary": "Lock in long-term survival margin."
        }
      }
    },
    "pg": {
      "title": "Permanent Sydney Contract or High-Rate Sunday Penalty Shifts",
      "description": "Stepping into permanent salaried role—or locking legal Sunday/public-holiday penalty shifts—raise your monthly AUD earnings well.",
      "choices": {
        "A": {
          "label": "Take Permanent Job With Paid Leave Perks",
          "summary": "Gain steady salary plus 4 weeks statutory paid holiday."
        },
        "B": {
          "label": "Prioritize Legal Sunday Shifts Inside 48-Hr Student Cap",
          "summary": "Maximize pay per hour without breaching student visa rules."
        },
        "C": {
          "label": "Push Extra Pay Straight Into 3-Month AUD Buffer",
          "summary": "Lock lasting Year-1 financial peace."
        }
      }
    }
  },
  "au_syd_15_medicare_transition_or_scholarship": {
    "en": {
      "title": "University International Merit Scholarship or PR Medicare Enrolment",
      "description": "Academic excellence unlocks a Sydney university tuition scholarship—or permanent-residency grant unlocks Services Australia Medicare enrolment, removing private OVHC premiums.",
      "choices": {
        "A": {
          "label": "Enroll in Medicare / Apply Scholarship Immediately",
          "summary": "Capture recurring monthly savings right away."
        },
        "B": {
          "label": "Redirect Savings Into Emergency Reserve",
          "summary": "Build durable 3-month Sydney runway."
        },
        "C": {
          "label": "Combine With Professional Networking",
          "summary": "Accelerate long-term Australian career trajectory."
        }
      }
    },
    "pg": {
      "title": "Sydney Merit Scholarship or PR Medicare Transition Savings",
      "description": "Strong grades unlock tuition scholarship—or permanent residency grant open Services Australia Medicare enrolment, removing private OVHC cost.",
      "choices": {
        "A": {
          "label": "Enroll in Medicare or Claim Scholarship Sharp-Sharp",
          "summary": "Capture immediate recurring monthly cash savings."
        },
        "B": {
          "label": "Route Savings Into Emergency Reserve",
          "summary": "Strengthen 3-month Sydney runway."
        },
        "C": {
          "label": "Invest Time Inside Career Network",
          "summary": "Accelerate senior Australian job growth."
        }
      }
    }
  },
  "au_syd_16_coe_tuition_census_date": {
    "en": {
      "title": "Australian University Census Date & CoE Tuition Instalment",
      "description": "Your Sydney university's semester census date arrives alongside international tuition payment—missing the deadline risks cancellation of your Confirmation of Enrolment (CoE).",
      "choices": {
        "A": {
          "label": "Clear Tuition Instalment Before Census Date",
          "summary": "Keep CoE and Subclass 500 visa 100% secure."
        },
        "B": {
          "label": "Apply for Official University Payment Instalment Plan",
          "summary": "Smooth AUD cashflow across the semester."
        },
        "C": {
          "label": "Miss Census Deadline & Trigger Admin Hold",
          "summary": "Risk late penalties and urgent student-compliance stress."
        }
      }
    },
    "pg": {
      "title": "Sydney University Census Date & CoE Tuition Instalment",
      "description": "Semester census date reach alongside international tuition bill at your Sydney uni—missing am fit put your Confirmation of Enrolment (CoE) at risk.",
      "choices": {
        "A": {
          "label": "Pay Tuition Instalment Before Census Date Reach",
          "summary": "Keep CoE and Subclass 500 student visa 100% secure."
        },
        "B": {
          "label": "Apply Official University Payment Instalment Plan",
          "summary": "Spread AUD tuition payment cleanly across semester."
        },
        "C": {
          "label": "Miss Census Date & Trigger Admin Hold",
          "summary": "Collect late charges and urgent visa compliance stress."
        }
      }
    }
  },
  "au_syd_17_oshc_extension_and_textbooks": {
    "en": {
      "title": "Sydney Clinical/Lab Placement Gear & OSHC Compliance Check",
      "description": "Your course requires mandatory placement uniforms, police/WWCC clearance, and lab textbooks right as mid-semester assignments peak in Sydney.",
      "choices": {
        "A": {
          "label": "Buy Second-Hand Textbooks & Complete NSW Clearances Early",
          "summary": "Cut upfront AUD spend while securing placement eligibility."
        },
        "B": {
          "label": "Buy Full New Campus Bookstore Kit",
          "summary": "Save time at higher immediate AUD cost."
        },
        "C": {
          "label": "Delay Clearance Paperwork Until Placement Week",
          "summary": "Risk missing mandatory placement hours."
        }
      }
    },
    "pg": {
      "title": "Sydney Clinical/Lab Placement Gear & OSHC Check",
      "description": "Your course ask mandatory placement uniform, NSW police/WWCC clearance, and textbooks right as mid-semester assignments choke.",
      "choices": {
        "A": {
          "label": "Buy Used Textbooks & Do NSW Clearances Early",
          "summary": "Save upfront AUD while securing placement slot cleanly."
        },
        "B": {
          "label": "Buy Brand-New Campus Bookstore Kit",
          "summary": "Fast setup at higher immediate AUD bill."
        },
        "C": {
          "label": "Delay Clearance Till Placement Week",
          "summary": "Risk losing mandatory course placement hours."
        }
      }
    }
  },
  "au_syd_18_nsw_regional_points_vs_sydney": {
    "en": {
      "title": "PTE Academic / Skills Assessment Push for Australian Roles",
      "description": "Competitive Sydney hiring and skilled-migration points push you to consider funding a PTE Academic exam or formal Australian skills assessment to unlock permanent roles.",
      "choices": {
        "A": {
          "label": "Complete Skills Assessment Early to Unlock Permanent Roles",
          "summary": "Strengthen both Sydney employer offers and skilled visa points."
        },
        "B": {
          "label": "Keep Casual Shift Cashflow First & Prepare Free Online",
          "summary": "Protect AUD buffer while studying for Superior English score."
        },
        "C": {
          "label": "Postpone Assessment Indefinitely While Paying Weekly Rent",
          "summary": "Extend casual-work limbo in expensive Sydney."
        }
      }
    },
    "pg": {
      "title": "PTE Academic & Skills Assessment Push for Australian Jobs",
      "description": "Tight Sydney hiring and migration points push you weigh paying AUD for PTE Academic or formal skills assessment to open permanent roles.",
      "choices": {
        "A": {
          "label": "Complete Skills Assessment Early for Permanent Roles",
          "summary": "Boost both Sydney job offers and skilled visa points."
        },
        "B": {
          "label": "Keep Casual Shift Cash & Prep Free Online First",
          "summary": "Guard AUD buffer while studying for Superior English score."
        },
        "C": {
          "label": "Keep Postponing While Paying Steep Weekly Rent",
          "summary": "Stretch casual-work limbo inside expensive Sydney."
        }
      }
    }
  },
  "au_syd_19_casual_roster_cancellation_sydney": {
    "en": {
      "title": "Western Sydney Casual Roster Cut With Zero Paid Sick Leave",
      "description": "A slow week hits your Western Sydney warehouse/hospitality venue—as a casual employee, your shifts are trimmed with zero guaranteed minimum hours or paid sick leave.",
      "choices": {
        "A": {
          "label": "Add Second Casual Employer (Aged Care / Events) Right Away",
          "summary": "Smooth weekly AUD earnings cleanly."
        },
        "B": {
          "label": "Use Casual Loading Reserve to Cover Weekly Rent",
          "summary": "Stay calm and spend freed hours on salaried interviews."
        },
        "C": {
          "label": "Pick Up Unprotected Cash Shifts",
          "summary": "Risk wage theft and Fair Work disputes."
        }
      }
    },
    "pg": {
      "title": "Western Sydney Casual Roster Cut & Zero Paid Sick Leave",
      "description": "Slow week hit your Western Sydney warehouse/hospitality job—as casual worker, roster drop with zero guaranteed hours or paid sick leave.",
      "choices": {
        "A": {
          "label": "Add Second Casual Employer (Aged Care / Events)",
          "summary": "Keep weekly AUD earnings smooth without gap."
        },
        "B": {
          "label": "Use Casual Loading Reserve Pay Weekly Rent",
          "summary": "Stay calm and use free days chase permanent interviews."
        },
        "C": {
          "label": "Enter Unprotected Cash-in-Hand Shifts",
          "summary": "Risk underpayment and Fair Work trouble."
        }
      }
    }
  },
  "au_syd_20_subclass_482_sponsor_lock": {
    "en": {
      "title": "Subclass 482 Sponsored Visa Probation & Continuity Focus",
      "description": "Working in Sydney on an employer-sponsored visa (Subclass 482) means clearing 6-month probation cleanly while maintaining mandatory OVHC health insurance.",
      "choices": {
        "A": {
          "label": "Confirm 6-Month Probation KPIs & Keep OVHC Auto-Pay Active",
          "summary": "Protect visa compliance and lock permanent standing."
        },
        "B": {
          "label": "Invest in Local Australian Industry Networking",
          "summary": "Build long-term career optionality across Sydney."
        },
        "C": {
          "label": "Grind Overtime Without Taking Rest Days",
          "summary": "Spike fatigue during your first Sydney year."
        }
      }
    },
    "pg": {
      "title": "Subclass 482 Sponsored Visa Probation & OVHC Continuity",
      "description": "Working in Sydney on employer-sponsored Subclass 482 visa mean passing 6-month probation cleanly while keeping mandatory OVHC cover active.",
      "choices": {
        "A": {
          "label": "Align 6-Month Probation KPIs & Auto-Pay OVHC",
          "summary": "Protect visa compliance and lock permanent job standing."
        },
        "B": {
          "label": "Build Local Australian Industry Network Early",
          "summary": "Create long-term career options across Sydney."
        },
        "C": {
          "label": "Grind Nonstop Overtime Without Rest Days",
          "summary": "Push fatigue high inside your first Sydney year."
        }
      }
    }
  },
  "au_syd_21_salary_packaging_and_super_cap": {
    "en": {
      "title": "Australian Salary Packaging & Pre-Tax Super Optimization",
      "description": "Now that your Sydney salaried contract is active, HR invites you to set up eligible salary packaging (especially valuable in NSW Health/NFP roles) or pre-tax Super contributions.",
      "choices": {
        "A": {
          "label": "Enroll in Compliant Salary Packaging for Rent/Living Expenses",
          "summary": "Boost monthly net AUD take-home cleanly under ATO rules."
        },
        "B": {
          "label": "Keep Simple Standard PAYG & Direct Savings to Buffer",
          "summary": "Zero admin complexity with steady monthly cash."
        },
        "C": {
          "label": "Ignore Benefits Briefing All Year",
          "summary": "Miss out on legal Australian tax savings."
        }
      }
    },
    "pg": {
      "title": "Australian Salary Packaging Boost Your Net Take-Home Pay",
      "description": "Now your Sydney salaried job active, HR invite you activate ATO-compliant salary packaging (big win in NSW Health/NFP) or Super optimization.",
      "choices": {
        "A": {
          "label": "Activate Compliant Salary Packaging for Rent/Living",
          "summary": "Raise monthly net AUD take-home legally under ATO rules."
        },
        "B": {
          "label": "Stick to Standard PAYG & Direct Savings to Buffer",
          "summary": "Zero admin stress with steady monthly cashflow."
        },
        "C": {
          "label": "Ignore Benefits Briefing Whole Year",
          "summary": "Leave legal Australian tax savings untouched."
        }
      }
    }
  },
  "rw_kgl_01_irembo_residence_permit_setup": {
    "en": {
      "title": "IremboGov Residence Permit Application & Police Clearance Verification",
      "description": "Transitioning from visa-free/arrival entry to a Rwandan work, student, or residence permit requires submitting notarized documents and criminal-record clearance on IremboGov.",
      "choices": {
        "A": {
          "label": "Submit Complete Document Pack on IremboGov Early",
          "summary": "Obtain permit cleanly via digital billing code with zero broker fees."
        },
        "B": {
          "label": "Pay Notary / Document Translation Services",
          "summary": "Resolve document formatting quickly to avoid permit rejection."
        },
        "C": {
          "label": "Let Initial 30-Day Entry Window Lapse",
          "summary": "Risk overstay penalties with Directorate General of Immigration."
        }
      }
    },
    "pg": {
      "title": "IremboGov Residence Permit Application & Police Clearance Check",
      "description": "Moving from arrival visa into Rwandan student, work, or residence permit require submitting notarized papers and police clearance on IremboGov.",
      "choices": {
        "A": {
          "label": "Upload Full Document Pack on IremboGov Early",
          "summary": "Collect permit cleanly via official billing code with zero middleman."
        },
        "B": {
          "label": "Pay Verified Notary & Translation Support",
          "summary": "Sort paperwork formatting sharply so application no get bounced."
        },
        "C": {
          "label": "Allow Initial 30-Day Entry Window Expire",
          "summary": "Risk daily overstay fines from Immigration Directorate."
        }
      }
    }
  },
  "rw_kgl_02_nida_foreigner_id": {
    "en": {
      "title": "NIDA Foreigner ID Registration Unlocks Full Kigali Banking & MoMo",
      "description": "Once your Rwandan residence permit is approved, registering with NIDA for your Foreigner ID unlocks higher Mobile Money (MoMo) limits, local bank accounts, and utility onboarding.",
      "choices": {
        "A": {
          "label": "Complete NIDA Biometrics Immediately After Permit",
          "summary": "Unlock local Kigali bank account and full MoMo tiers."
        },
        "B": {
          "label": "Use Passport-Linked Temporary MoMo Meanwhile",
          "summary": "Transact daily in cashless Kigali while ID prints."
        },
        "C": {
          "label": "Rely Only on International Card Withdrawals",
          "summary": "Pay avoidable cross-border FX fees on every purchase."
        }
      }
    },
    "pg": {
      "title": "NIDA Foreigner ID Unlocks Local Kigali Banking & Full MoMo Limits",
      "description": "After Rwandan residence permit clear, NIDA Foreigner ID biometrics open higher Mobile Money (MoMo) tiers, local bank accounts, and smooth utility setup.",
      "choices": {
        "A": {
          "label": "Complete NIDA Biometrics Right After Permit Approval",
          "summary": "Open Kigali bank account and full cashless MoMo access."
        },
        "B": {
          "label": "Manage Passport-Linked Temporary MoMo Meanwhile",
          "summary": "Pay daily rides and market smoothly while ID card dey print."
        },
        "C": {
          "label": "Use Foreign Nigerian Card Withdrawals Only",
          "summary": "Lose money on cross-border FX spreads every single week."
        }
      }
    }
  },
  "rw_kgl_03_rra_paye_and_rssb_deductions": {
    "en": {
      "title": "RRA PAYE & RSSB Statutory Deductions on First Kigali Payslip",
      "description": "Your first formal Kigali salary statement deducts progressive RRA Pay As You Earn (PAYE) income tax plus RSSB pension, maternity, and medical contributions—all settled in whole Rwandan Francs.",
      "choices": {
        "A": {
          "label": "Confirm Gross vs. Net Contract Terms With HR",
          "summary": "Align monthly rent and remittance budget to true net RWF pay."
        },
        "B": {
          "label": "Verify Employer Remits RSSB via Ishema Portal",
          "summary": "Protect your statutory pension and medical eligibility."
        },
        "C": {
          "label": "Budget From Gross Offer Without Checking Deductions",
          "summary": "Run avoidable monthly shortfalls in Kigali."
        }
      }
    },
    "pg": {
      "title": "RRA PAYE & RSSB Statutory Cuts on First Kigali Salary Slip",
      "description": "Your first formal Kigali payslip deduct RRA Pay As You Earn (PAYE) income tax plus RSSB pension, maternity, and medical funds in whole Francs.",
      "choices": {
        "A": {
          "label": "Confirm Net vs. Gross Terms With HR",
          "summary": "Match monthly rent and Naija transfer to real net RWF salary."
        },
        "B": {
          "label": "Verify Employer Remit RSSB on Ishema Portal",
          "summary": "Protect your pension savings and Rwandan social cover."
        },
        "C": {
          "label": "Plan Monthly Spending From Gross Offer Only",
          "summary": "Fall into recurring cash shortfalls every month."
        }
      }
    }
  },
  "rw_kgl_04_mutuelle_vs_private_health_insurance": {
    "en": {
      "title": "Healthcare Cover Check: Mutuelle de Santé (CBHI) vs. RAMA / Private HMO",
      "description": "You learn that while Rwanda's Mutuelle de Santé (CBHI) serves qualifying resident households, foreign professionals and international students generally enroll in RSSB RAMA or private medical insurance.",
      "choices": {
        "A": {
          "label": "Enroll in Employer RAMA or Local Private Medical Plan",
          "summary": "Ensure seamless access to Kigali clinics (King Faisal / Legacy)."
        },
        "B": {
          "label": "Confirm University Student Health Coverage",
          "summary": "Verify campus medical policy before paying extra premiums."
        },
        "C": {
          "label": "Pay Cash Only Without Medical Insurance",
          "summary": "Save monthly premiums but risk high emergency hospital bills."
        }
      }
    },
    "pg": {
      "title": "Kigali Health Cover: Mutuelle (CBHI) vs. RAMA / Private HMO",
      "description": "Rwanda Mutuelle de Santé (CBHI) serve qualifying resident households, while expat workers and foreign students normally carry RSSB RAMA or private medical cover.",
      "choices": {
        "A": {
          "label": "Enroll Inside Employer RAMA or Local Private HMO",
          "summary": "Access King Faisal and Legacy clinics smoothly without surprise cash bill."
        },
        "B": {
          "label": "Verify University Campus Student Medical Cover",
          "summary": "Check school health policy before paying duplicate insurance."
        },
        "C": {
          "label": "Move Around Cash-Only Without Health Insurance",
          "summary": "Save monthly premium today, but risk heavy emergency hospital bill."
        }
      }
    }
  },
  "rw_kgl_05_kigali_expat_vs_local_rent_pricing": {
    "en": {
      "title": "USD-Quoted Expat Apartments vs. RWF Local Leases in Kigali",
      "description": "Furnished apartments in Kimihurura or Nyarutarama are often quoted in USD at steep expat rates, whereas renting in RWF in Remera, Kicukiro, or Kimironko dramatically lowers monthly burn.",
      "choices": {
        "A": {
          "label": "Lease an RWF-Priced Flat in Remera, Kimironko, or Kicukiro",
          "summary": "Keep monthly rent aligned with local RWF economics."
        },
        "B": {
          "label": "Share a Furnished House With Fellow Tech/Grad Peers",
          "summary": "Split rent, fibre internet, and security costs evenly."
        },
        "C": {
          "label": "Sign a USD-Denominated Luxury Expat Apartment",
          "summary": "Lock high fixed burn exposed to USD appreciation."
        }
      }
    },
    "pg": {
      "title": "USD-Quoted Expat Villas vs. RWF Local Apartments in Kigali",
      "description": "Furnished flats inside Kimihurura or Nyarutarama often charge steep USD expat rates, whereas RWF flats inside Remera, Kicukiro, or Kimironko slash burn.",
      "choices": {
        "A": {
          "label": "Rent RWF-Priced Flat in Remera, Kimironko, or Kicukiro",
          "summary": "Keep housing aligned with local RWF salary and avoid dollar rent."
        },
        "B": {
          "label": "Share Furnished House With Tech/Grad Peers",
          "summary": "Split rent, fibre internet, and security guard evenly."
        },
        "C": {
          "label": "Sign USD-Quoted Luxury Expat Apartment",
          "summary": "Carry heavy monthly burn wey jump anytime dollar rise."
        }
      }
    }
  },
  "rw_kgl_06_tap_and_go_and_moto_commute": {
    "en": {
      "title": "Kigali Tap&Go Cashless Bus Card vs. Daily Moto-Taxi Commuting",
      "description": "Kigali's public buses run cashlessly on Tap&Go smart cards at very low RWF fares, while relying daily on metered moto-taxis or Yego cabs multiplies monthly transport costs.",
      "choices": {
        "A": {
          "label": "Load Tap&Go Card for Daily Bus Routes",
          "summary": "Keep monthly Kigali commute very affordable and predictable."
        },
        "B": {
          "label": "Mix Tap&Go Buses With Occasional Metered Motos",
          "summary": "Balance speed during rainy season with budget control."
        },
        "C": {
          "label": "Use Private Cabs / Motos for Every Trip",
          "summary": "Inflate monthly RWF transport burn rapidly."
        }
      }
    },
    "pg": {
      "title": "Kigali Tap&Go Cashless Bus vs. Daily Moto-Taxi Budget",
      "description": "Kigali clean public buses use Tap&Go smart card at very cheap RWF fares, while riding metered moto-taxis or Yego cabs everywhere multiply spend.",
      "choices": {
        "A": {
          "label": "Load Tap&Go Smart Card for Daily Bus",
          "summary": "Keep monthly Kigali transport lean and steady."
        },
        "B": {
          "label": "Mix Tap&Go Bus With Metered Moto When Rain Fall",
          "summary": "Balance fast movement during rain with strict budget."
        },
        "C": {
          "label": "Ride Private Cabs & Motos Every Trip",
          "summary": "Push monthly RWF transport spending way above plan."
        }
      }
    }
  },
  "rw_kgl_07_prepaid_cashpower_and_fibre_setup": {
    "en": {
      "title": "REG Prepaid CashPower Electricity & Home Fibre Internet Setup",
      "description": "Kigali apartments use prepaid REG CashPower tokens (via MoMo) and reliable fibre/4G internet—requiring upfront router setup and smart monitoring for electric water heaters.",
      "choices": {
        "A": {
          "label": "Track CashPower Tier & Share Fibre With Flatmates",
          "summary": "Keep monthly power and remote-work internet lean."
        },
        "B": {
          "label": "Install Dedicated High-Speed Fibre for Remote Work",
          "summary": "Pay slightly more monthly to guarantee reliable client calls."
        },
        "C": {
          "label": "Leave Water Heater Running 24/7",
          "summary": "Push monthly CashPower into higher RWF tariff brackets."
        }
      }
    },
    "pg": {
      "title": "REG Prepaid CashPower Light & Home Fibre Setup",
      "description": "Kigali apartments run prepaid REG CashPower tokens via MoMo plus fast fibre/4G internet—requiring router setup and watching electric water heater usage.",
      "choices": {
        "A": {
          "label": "Watch CashPower Tier & Share Fibre Cost",
          "summary": "Keep power tokens and remote-work internet very affordable."
        },
        "B": {
          "label": "Install Dedicated High-Speed Fibre for Remote Calls",
          "summary": "Pay small extra monthly for rock-solid client video meetings."
        },
        "C": {
          "label": "Leave Electric Water Heater On 24/7",
          "summary": "Jump CashPower meter into pricier RWF tariff bands fast."
        }
      }
    }
  },
  "rw_kgl_08_imported_groceries_vs_kimironko_market": {
    "en": {
      "title": "Imported Supermarket Markups vs. Kimironko Fresh Produce Market",
      "description": "Shopping exclusively at upscale Kigali supermarkets for imported brands doubles your food bill compared to buying fresh local produce at Kimironko or Nyabugogo markets.",
      "choices": {
        "A": {
          "label": "Shop Weekly Fresh Produce at Kimironko Market",
          "summary": "Cut monthly food spend significantly with fresh local staples."
        },
        "B": {
          "label": "Blend Local Markets With Selective Supermarket Staples",
          "summary": "Maintain comfort and dietary variety at moderate cost."
        },
        "C": {
          "label": "Buy Imported Brands & Dine Out Daily in Kimihurura",
          "summary": "Drain RWF runway much faster than budgeted."
        }
      }
    },
    "pg": {
      "title": "Pricey Imported Supermarkets vs. Kimironko Fresh Produce Market",
      "description": "Buying imported brands inside upscale Kigali supermarkets double your grocery bill compared to fresh food shopping at Kimironko or Nyabugogo markets.",
      "choices": {
        "A": {
          "label": "Buy Fresh Weekly Staples at Kimironko Market",
          "summary": "Slash monthly food spend heavily with fresh local harvest."
        },
        "B": {
          "label": "Combine Local Markets With Selective Supermarket Items",
          "summary": "Keep balanced variety while controlling monthly food bill."
        },
        "C": {
          "label": "Buy Imported Brands & Eat Out Daily Kimihurura",
          "summary": "Drain RWF runway much faster than expected."
        }
      }
    }
  },
  "rw_kgl_09_small_local_job_market_competition": {
    "en": {
      "title": "Compact Local Corporate Market & Remote/Regional Role Strategy",
      "description": "Kigali's domestic corporate market is smaller than Lagos or London, meaning local salaried openings can be selective—pushing job hunters to pair local networking with regional or remote roles.",
      "choices": {
        "A": {
          "label": "Network at Kigali Tech Hubs (Norrsken / Innovation City)",
          "summary": "Connect with regional NGOs, fintechs, and pan-African startups."
        },
        "B": {
          "label": "Combine Local Consulting With Remote International Clients",
          "summary": "Earn FX/RWF income cleanly while complying with RRA tax rules."
        },
        "C": {
          "label": "Wait Passively for Local Job Board Replies",
          "summary": "Extend unemployment period and drain savings."
        }
      }
    },
    "pg": {
      "title": "Compact Kigali Job Market & Regional/Remote Role Strategy",
      "description": "Kigali domestic corporate space smaller than Lagos or London, so job seekers dey combine local hub networking with remote or pan-African roles.",
      "choices": {
        "A": {
          "label": "Network at Norrsken & Kigali Innovation City",
          "summary": "Meet NGOs, fintech teams, and pan-African startups hiring locally."
        },
        "B": {
          "label": "Mix Local Consulting With Remote Foreign Clients",
          "summary": "Bring extra FX/RWF cleanly while respecting RRA tax rules."
        },
        "C": {
          "label": "Wait Quietly for Local Job Portal Replies",
          "summary": "Stretch out job search and burn through RWF reserve."
        }
      }
    }
  },
  "rw_kgl_10_student_work_permit_and_tuition_fx": {
    "en": {
      "title": "University Tuition Exchange Exposure (USD/RWF) & Campus Internship Rules",
      "description": "Several international universities in Kigali (e.g. CMU-Africa, ALU) quote fees or stipends in USD while living costs are in RWF, requiring careful multi-currency planning.",
      "choices": {
        "A": {
          "label": "Apply for Campus Research / Teaching Fellowship",
          "summary": "Offset living costs legally inside your university ecosystem."
        },
        "B": {
          "label": "Plan Tuition Conversions Early With BNR-Licensed Banks",
          "summary": "Avoid panic last-minute FX spreads."
        },
        "C": {
          "label": "Wait Until Registration Deadline to Convert Naira",
          "summary": "Absorb unfavourable spot FX spreads."
        }
      }
    },
    "pg": {
      "title": "USD-Quoted University Tuition Exposure & Campus Fellowship Rules",
      "description": "International universities inside Kigali (e.g. CMU-Africa, ALU) quote fees or stipends in USD while rent pay in RWF, calling for smart FX timing.",
      "choices": {
        "A": {
          "label": "Apply Campus Research or Teaching Fellowship",
          "summary": "Cover monthly living expenses legally inside campus ecosystem."
        },
        "B": {
          "label": "Plan Tuition FX Early Through BNR-Licensed Banks",
          "summary": "Dodge last-minute panic exchange spreads."
        },
        "C": {
          "label": "Wait Till Registration Deadline Convert Naira",
          "summary": "Absorb unfavourable rush FX rates."
        }
      }
    }
  },
  "rw_kgl_11_diaspora_remittance_kigali_lagos": {
    "en": {
      "title": "Cross-Border Support Back to Nigeria & Intra-Africa Transfer Fees",
      "description": "Sending money from Kigali back to Lagos involves cross-border transfer fees and RWF/NGN FX conversion spreads that must be budgeted carefully alongside local rent.",
      "choices": {
        "A": {
          "label": "Compare Licensed Cross-Border Fintechs & Cap Monthly Transfer",
          "summary": "Minimize FX friction while keeping Kigali rent safe."
        },
        "B": {
          "label": "Send Full Requested Amount via Bank Wire",
          "summary": "Meet urgency at higher transfer cost."
        },
        "C": {
          "label": "Explain Early Relocation Budget to Family",
          "summary": "Pause transfers until income stabilizes."
        }
      }
    },
    "pg": {
      "title": "Sending Money Back to Lagos & Intra-Africa FX Transfer Charges",
      "description": "Wiring support from Kigali back home involve cross-border transfer fees and RWF/NGN exchange spreads wey you must budget carefully around rent.",
      "choices": {
        "A": {
          "label": "Compare Licensed Fintechs & Set Monthly Remittance Cap",
          "summary": "Lower transfer fees while keeping Kigali rent money untouched."
        },
        "B": {
          "label": "Send Full Requested Cash via Bank Wire",
          "summary": "Sort family urgently, though bank wire fee go bite."
        },
        "C": {
          "label": "Explain Early Relocation Runway Back Home",
          "summary": "Pause transfers until steady Kigali income settle."
        }
      }
    }
  },
  "rw_kgl_12_umuganda_and_cultural_adaptation": {
    "en": {
      "title": "Monthly Umuganda Community Day & Adjusting to Quiet Kigali Pace",
      "description": "On the last Saturday morning of every month (Umuganda), shops and transit pause for community service—a memorable cultural shift from nonstop Lagos energy alongside Kinyarwanda/French everyday phrases.",
      "choices": {
        "A": {
          "label": "Join Neighbourhood Umuganda & Learn Basic Kinyarwanda",
          "summary": "Build genuine local friendships and neighbourhood trust."
        },
        "B": {
          "label": "Plan Groceries Friday Evening & Connect With Nigerian Expats",
          "summary": "Avoid Saturday morning inconvenience while staying connected."
        },
        "C": {
          "label": "Stay Frustrated Comparing Everything to Lagos",
          "summary": "Deepen cultural fatigue and homesickness."
        }
      }
    },
    "pg": {
      "title": "Last-Saturday Umuganda Day & Adjusting to Quiet Kigali Rhythm",
      "description": "Every last Saturday morning (Umuganda), shops and buses pause for community sanitation—big pace shift from Lagos hustle plus everyday Kinyarwanda.",
      "choices": {
        "A": {
          "label": "Join Local Umuganda & Learn Everyday Kinyarwanda",
          "summary": "Build real neighbourhood trust and smooth daily living."
        },
        "B": {
          "label": "Shop Friday Evening & Link Naija Expat Community",
          "summary": "Avoid Saturday morning rush while enjoying good diaspora peers."
        },
        "C": {
          "label": "Stay Grumbling Comparing Kigali to Lagos",
          "summary": "Feed homesickness and slow down emotional settling."
        }
      }
    }
  },
  "rw_kgl_13_pan_african_hub_role_offer": {
    "en": {
      "title": "Regional Pan-African Tech / NGO / Finance Role Offer in Kigali",
      "description": "Connections made at Kigali's tech hubs and pan-African institutions convert into a regional salaried role with employer health insurance and strong RWF/USD compensation.",
      "choices": {
        "A": {
          "label": "Accept Role & Keep Lean RWF Housing",
          "summary": "Build a rapid 6-month emergency cushion."
        },
        "B": {
          "label": "Confirm Employer Handles DGIE Work Permit & RSSB",
          "summary": "Eliminate administrative overhead and renewal fees."
        },
        "C": {
          "label": "Move Into High-End USD Expat Villa Immediately",
          "summary": "Erode savings gain through luxury fixed rent."
        }
      }
    },
    "pg": {
      "title": "Pan-African Tech / NGO / Finance Regional Role Offer in Kigali",
      "description": "Networking inside Kigali hubs and regional institutions land you salaried role with employer medical cover and strong RWF/USD compensation.",
      "choices": {
        "A": {
          "label": "Take Role & Keep Modest RWF Housing",
          "summary": "Stack 6-month emergency cushion sharp-sharp."
        },
        "B": {
          "label": "Confirm Employer Handle DGIE Permit & RSSB",
          "summary": "Remove visa renewal stress and statutory paperwork cost."
        },
        "C": {
          "label": "Upgrade Sharp-Sharp to USD Expat Villa",
          "summary": "Spend away big part of salary rise inside luxury dollar rent."
        }
      }
    }
  },
  "rw_kgl_14_low_overhead_business_or_freelance_registration": {
    "en": {
      "title": "Fast Digital Consulting / Startup Setup & Pan-African Client Income",
      "description": "Rwanda's streamlined digital registration ecosystem enables skilled newcomers (with appropriate permit status) to bill regional consulting projects cleanly.",
      "choices": {
        "A": {
          "label": "Verify Permit Eligibility & Declare Income Cleanly via RRA",
          "summary": "Earn extra income compliantly with zero tax-penalty risk."
        },
        "B": {
          "label": "Park Project Earnings in Emergency Reserve",
          "summary": "Insulate yourself against unexpected permit or travel costs."
        },
        "C": {
          "label": "Invest Portion in Local Coworking & Client Networking",
          "summary": "Build recurring regional pipeline."
        }
      }
    },
    "pg": {
      "title": "Digital Consulting / Freelance Registration & Regional Billing",
      "description": "Rwanda smooth digital business registration let skilled newcomers with right permit bill pan-African consulting work cleanly.",
      "choices": {
        "A": {
          "label": "Verify Permit Status & Declare Income Cleanly on RRA",
          "summary": "Earn extra legal income with zero tax penalty headache."
        },
        "B": {
          "label": "Lock Project Money Inside Emergency Buffer",
          "summary": "Protect against surprise permit or travel bills."
        },
        "C": {
          "label": "Reinvest Part Into Coworking & Client Networking",
          "summary": "Grow steady regional consulting pipeline."
        }
      }
    }
  },
  "rw_kgl_15_kigali_fellowship_or_tuition_grant": {
    "en": {
      "title": "African Graduate Fellowship or Research Grant Stipend in Kigali",
      "description": "Strong academic performance at a Kigali university earns a Mastercard Foundation / departmental research stipend or housing grant.",
      "choices": {
        "A": {
          "label": "Save Monthly Stipend Surplus in RWF Reserve",
          "summary": "Finish Year 1 with a strong post-graduation buffer."
        },
        "B": {
          "label": "Fund Industry Certifications & Regional Conferences",
          "summary": "Boost employability across East and West Africa."
        },
        "C": {
          "label": "Keep Lifestyle Grounded & Support Family Modestly",
          "summary": "Balance gratitude with financial discipline."
        }
      }
    },
    "pg": {
      "title": "African Graduate Fellowship or Research Stipend Awarded in Kigali",
      "description": "Strong grades inside Kigali university unlock Mastercard Foundation / departmental research stipend or housing grant.",
      "choices": {
        "A": {
          "label": "Save Monthly Stipend Balance in RWF Reserve",
          "summary": "Finish Year 1 with solid post-graduation safety net."
        },
        "B": {
          "label": "Fund Industry Certifications & Regional Summits",
          "summary": "Boost career edge across East and West Africa."
        },
        "C": {
          "label": "Keep Modest Living & Help Home Reasonably",
          "summary": "Balance appreciation with disciplined cash buffer."
        }
      }
    }
  },
  "rw_kgl_16_kigali_campus_housing_vs_remera": {
    "en": {
      "title": "Kigali Campus Residence vs. Shared RWF Apartment in Remera",
      "description": "Your Kigali university residence offers walkable convenience near campus, while a shared RWF apartment in Remera or Kimironko cuts monthly housing costs significantly.",
      "choices": {
        "A": {
          "label": "Share RWF Apartment in Remera With Course Mates",
          "summary": "Lower monthly housing burn while staying on Tap&Go bus routes."
        },
        "B": {
          "label": "Stay in Campus Residence Through Heavy Project Term",
          "summary": "Save commute hours and enjoy stable campus power/fibre."
        },
        "C": {
          "label": "Rent Solo Furnished Studio Near Nyarutarama",
          "summary": "Increase monthly RWF burn rapidly on a student budget."
        }
      }
    },
    "pg": {
      "title": "Kigali Campus Hostel vs. Shared RWF Apartment in Remera",
      "description": "University hostel close to campus convenient, while shared RWF flat in Remera or Kimironko slash monthly student housing burn well.",
      "choices": {
        "A": {
          "label": "Share RWF Flat in Remera With Course Mates",
          "summary": "Cut monthly housing cost while riding cheap Tap&Go bus."
        },
        "B": {
          "label": "Stay Inside Campus Hostel Through Heavy Term",
          "summary": "Save commute time with steady campus light and fibre."
        },
        "C": {
          "label": "Rent Solo Furnished Studio Around Nyarutarama",
          "summary": "Push monthly RWF burn way above student budget."
        }
      }
    }
  },
  "rw_kgl_17_student_permit_renewal_dgie": {
    "en": {
      "title": "Annual Student Permit Renewal on IremboGov",
      "description": "Your Rwandan student residence permit approaches annual renewal—requiring updated university enrolment confirmation, medical cover proof, and IremboGov billing settlement.",
      "choices": {
        "A": {
          "label": "Submit Enrolment Letter & Renew Early on IremboGov",
          "summary": "Maintain continuous legal student status cleanly."
        },
        "B": {
          "label": "Confirm Campus International Office Batch Filing",
          "summary": "Avoid document errors with university support."
        },
        "C": {
          "label": "Miss Renewal Window After Semester Exams",
          "summary": "Risk DGIE late-renewal penalties."
        }
      }
    },
    "pg": {
      "title": "Annual Rwandan Student Permit Renewal on IremboGov",
      "description": "Your Rwandan student permit near annual renewal—requiring fresh university enrolment letter, medical cover proof, and IremboGov billing payment.",
      "choices": {
        "A": {
          "label": "Upload Enrolment Letter & Renew Early on IremboGov",
          "summary": "Keep legal student stay smooth with zero rush."
        },
        "B": {
          "label": "Use Campus International Office Batch Filing",
          "summary": "Avoid document mistakes with university guidance."
        },
        "C": {
          "label": "Miss Renewal Window After Semester Exam",
          "summary": "Risk DGIE late-renewal surcharge."
        }
      }
    }
  },
  "rw_kgl_18_kigali_expat_permit_sponsor_hunt": {
    "en": {
      "title": "Work Permit Sponsorship Screening Among Local Kigali Firms",
      "description": "Several local Kigali SMEs hesitate to sponsor foreign work permits unless a role sits on Rwanda's scarce-skills occupation list—steering your search toward pan-African NGOs and regional tech hubs.",
      "choices": {
        "A": {
          "label": "Focus on Pan-African NGOs, Fintechs & Norrsken Startups",
          "summary": "Target employers experienced with DGIE foreign work permits."
        },
        "B": {
          "label": "Offer Short Paid Pilot Project to Prove Impact",
          "summary": "Convert hesitant Kigali founders into sponsors."
        },
        "C": {
          "label": "Keep Applying Only to Local Junior Listings",
          "summary": "Extend job hunt while burning RWF savings."
        }
      }
    },
    "pg": {
      "title": "Work Permit Sponsorship Filter Among Local Kigali Firms",
      "description": "Small local Kigali companies dey slow to sponsor foreign work permit unless role sit inside Rwanda scarce skills—steering focus to NGOs and tech hubs.",
      "choices": {
        "A": {
          "label": "Target Pan-African NGOs, Fintechs & Norrsken Hubs",
          "summary": "Focus on employers experienced with DGIE foreign permits."
        },
        "B": {
          "label": "Pitch Short Paid Pilot Project Prove Value",
          "summary": "Turn hesitant Kigali founders into solid sponsors."
        },
        "C": {
          "label": "Apply Only to Local Junior Job Listings",
          "summary": "Stretch job hunt while RWF savings keep dropping."
        }
      }
    }
  },
  "rw_kgl_19_coworking_hub_burn_kigali": {
    "en": {
      "title": "Kigali Coworking Pass, Networking Coffee & Client Transport Costs",
      "description": "Staying visible at Kigali innovation hubs (Norrsken, Westerwelle, Impact Hub) opens high-value leads—but coworking passes and moto trips across hills add up on a job-hunter budget.",
      "choices": {
        "A": {
          "label": "Attend Free Community Demo Days & Use Home Fibre",
          "summary": "Capture hub networking without high monthly desk fees."
        },
        "B": {
          "label": "Buy Flex 10-Day Coworking Pass for Client Meetings",
          "summary": "Balance professional visibility with controlled RWF spend."
        },
        "C": {
          "label": "Pay Full Private Desk + Daily Yego Cabs",
          "summary": "Drain RWF runway faster than planned."
        }
      }
    },
    "pg": {
      "title": "Kigali Coworking Pass, Networking Coffee & Moto Costs",
      "description": "Showing face at Norrsken, Westerwelle, and Impact Hub open strong leads—but coworking passes and daily moto climbs across Kigali hills add up.",
      "choices": {
        "A": {
          "label": "Attend Free Hub Demo Days & Work From Home Fibre",
          "summary": "Build solid Kigali network without heavy monthly desk rent."
        },
        "B": {
          "label": "Buy 10-Day Flex Coworking Pass for Client Meetings",
          "summary": "Balance sharp visibility with disciplined RWF spending."
        },
        "C": {
          "label": "Pay Full Private Desk Plus Daily Yego Cab",
          "summary": "Drain RWF runway much faster than budgeted."
        }
      }
    }
  },
  "rw_kgl_20_rwanda_work_permit_probation_rra": {
    "en": {
      "title": "Kigali Employment Probation & Verifying RRA TIN + RSSB Remittances",
      "description": "During your formal Kigali probation period, you verify that HR has registered your RRA TIN and is remitting monthly RSSB pension and maternity contributions accurately.",
      "choices": {
        "A": {
          "label": "Verify RRA TIN & RSSB Ishema Statement With HR Early",
          "summary": "Protect your tax clearance and future permit renewal."
        },
        "B": {
          "label": "Focus on 90-Day Deliverables & Check Slip Quarterly",
          "summary": "Clear probation cleanly with light admin effort."
        },
        "C": {
          "label": "Never Audit Statutory Remittances in Year 1",
          "summary": "Risk unpleasant tax-clearance surprises at permit renewal."
        }
      }
    },
    "pg": {
      "title": "Kigali Employment Probation & Checking RRA TIN + RSSB",
      "description": "During formal Kigali probation, you confirm say HR register your RRA TIN and remit monthly RSSB pension and maternity contributions cleanly.",
      "choices": {
        "A": {
          "label": "Verify RRA TIN & RSSB Ishema Statement Early",
          "summary": "Protect tax clearance and smooth future permit renewal."
        },
        "B": {
          "label": "Deliver 90-Day Goals & Audit Payslip Quarterly",
          "summary": "Clear probation sharply with light admin stress."
        },
        "C": {
          "label": "Never Check Statutory Remittances in Year 1",
          "summary": "Risk surprise tax-clearance issues at renewal time."
        }
      }
    }
  },
  "rw_kgl_21_kigali_regional_travel_per_diem": {
    "en": {
      "title": "East Africa Regional Work Assignment & Travel Per Diem Bonus",
      "description": "Your Kigali employer sends you on a 2-week regional project sprint to Nairobi/Kampala—bringing official travel per diems and strong leadership visibility alongside tight deadlines.",
      "choices": {
        "A": {
          "label": "Lead Sprint & Bank Unused Per Diem Into RWF Reserve",
          "summary": "Grow savings buffer and accelerate promotion standing."
        },
        "B": {
          "label": "Use Regional Trip to Build Pan-African Industry Network",
          "summary": "Convert work travel into long-term career leverage."
        },
        "C": {
          "label": "Overcommit Without Rest Between Flights",
          "summary": "Earn per diem while raising mid-year fatigue."
        }
      }
    },
    "pg": {
      "title": "East Africa Regional Work Trip & Travel Per Diem Bonus",
      "description": "Your Kigali company send you on 2-week regional project sprint to Nairobi/Kampala—bringing paid travel per diems and leadership visibility.",
      "choices": {
        "A": {
          "label": "Lead Sprint & Save Unused Per Diem in RWF Reserve",
          "summary": "Boost cash buffer and strengthen promotion case."
        },
        "B": {
          "label": "Use Trip Build Pan-African Industry Network",
          "summary": "Turn work travel into lasting regional career leverage."
        },
        "C": {
          "label": "Overcommit Back-to-Back Without Rest",
          "summary": "Collect per diem while pushing mid-year fatigue up."
        }
      }
    }
  }
};

export function getLocalizedScenarioText(
  eventId: string | null | undefined,
  lang: LanguageType
): LocalizedScenarioLang | null {
  if (!eventId) return null;
  const entry = SCENARIO_TRANSLATIONS[eventId];
  if (!entry) return null;
  return lang === "pidgin" ? entry.pg : entry.en;
}
