from __future__ import annotations

import re
from typing import Dict, List, Optional, Tuple

from agent.schemas import (
    ChoiceOption,
    DemoPreset,
    DestinationProfile,
    LanguageType,
    PathwayType,
    ShockEvent,
)
from data.world_countries import WORLD_COUNTRIES


def _make_profile(
    id: str,
    city_name: str,
    country: str,
    airport_code: str,
    flag_emoji: str,
    currency_code: str,
    currency_symbol: str,
    fx_rate: float,
    upfront_breakdown: Dict[str, float],
    monthly_breakdown: Dict[str, float],
    pathway_income: Dict[str, float],
    visa_notes: str,
    is_custom: bool = False,
) -> DestinationProfile:
    upfront_total = round(sum(upfront_breakdown.values()), 2)
    monthly_total = round(sum(monthly_breakdown.values()), 2)
    return DestinationProfile(
        id=id,
        city_name=city_name,
        country=country,
        airport_code=airport_code,
        flag_emoji=flag_emoji,
        currency_code=currency_code,
        currency_symbol=currency_symbol,
        fx_rate=fx_rate,
        upfront_cost_local=upfront_total,
        upfront_breakdown=upfront_breakdown,
        monthly_burn_local=monthly_total,
        monthly_breakdown=monthly_breakdown,
        pathway_income=pathway_income,
        visa_notes=visa_notes,
        is_custom=is_custom,
    )


FEATURED_CITIES: List[DestinationProfile] = [
    _make_profile(
        id="manchester",
        city_name="Manchester",
        country="United Kingdom",
        airport_code="MAN",
        flag_emoji="🇬🇧",
        currency_code="GBP",
        currency_symbol="£",
        fx_rate=1769.0,
        upfront_breakdown={
            "Lagos → Manchester Flight & Luggage": 720.0,
            "5-Week Tenancy Deposit (Escrow)": 800.0,
            "Winter Coat, Bedding & UK SIM/Setup": 380.0,
        },
        monthly_breakdown={
            "Shared House / Studio Rent": 650.0,
            "Ofgem Gas, Heating & Water": 165.0,
            "Aldi/Lidl + African Groceries": 190.0,
            "Bee Network Bus & Tram Pass": 85.0,
            "Council Tax / Bills & Mobile": 100.0,
        },
        pathway_income={
            "student": 740.0,              # 20-hr/wk term-time cap net
            "job_hunter": 620.0,           # Gig/temp shifts after Month 1
            "relocating_with_job": 1980.0, # Skilled Worker net after PAYE & NI
        },
        visa_notes="Strict 20-hr/week student work cap, 5-week tenancy deposit, Council Tax traps, and brutal winter heating bills.",
    ),
    _make_profile(
        id="toronto",
        city_name="Toronto",
        country="Canada",
        airport_code="YYZ",
        flag_emoji="🇨🇦",
        currency_code="CAD",
        currency_symbol="C$",
        fx_rate=951.0,
        upfront_breakdown={
            "Lagos → Toronto Pearson Flight": 1650.0,
            "Last Month Rent Deposit (Ontario Escrow)": 1350.0,
            "Sub-Zero Parka, Boots & Presto Setup": 650.0,
        },
        monthly_breakdown={
            "Shared Condo / Basement Rent": 1350.0,
            "No Frills & Afro-Caribbean Groceries": 350.0,
            "Hydro, Winter Heating & Fiber": 185.0,
            "TTC Monthly Presto Pass": 155.0,
        },
        pathway_income={
            "student": 1150.0,             # 24-hr off-campus cap net
            "job_hunter": 780.0,           # Survival shifts while fighting 'Canadian Experience' wall
            "relocating_with_job": 3150.0, # Net CAD take-home after CRA & CPP/EI
        },
        visa_notes="Landlords demand upfront rent without Canadian credit score, plus the infamous 'Canadian Experience' hiring wall.",
    ),
    _make_profile(
        id="berlin",
        city_name="Berlin",
        country="Germany",
        airport_code="BER",
        flag_emoji="🇩🇪",
        currency_code="EUR",
        currency_symbol="€",
        fx_rate=1485.0,
        upfront_breakdown={
            "Lagos → Berlin BER Flight": 820.0,
            "3-Month Kaution Security Deposit (Escrow)": 2250.0,
            "Anmeldung, Winter Gear & Initial Setup": 530.0,
        },
        monthly_breakdown={
            "Warmmiete (Rent + Nebenkosten)": 980.0,
            "Lidl/Rewe & Afroshop Groceries": 290.0,
            "Statutory Health / Buffer": 130.0,
            "Rundfunkbeitrag, Fiber & Liability Ins.": 82.0,
            "Deutschlandticket Transit": 58.0,
        },
        pathway_income={
            "student": 890.0,              # Werkstudent / Minijob 20-hr cap
            "job_hunter": 680.0,           # Chancenkarte part-time cap
            "relocating_with_job": 2250.0, # Blue Card net after Steuerklasse I & Krankenkasse
        },
        visa_notes="3-month Kaution deposit drains Day-1 cash, and delayed Anmeldung/Steuer-ID triggers punitive Tax Class VI deductions.",
    ),
    _make_profile(
        id="houston",
        city_name="Houston",
        country="United States",
        airport_code="IAH",
        flag_emoji="🇺🇸",
        currency_code="USD",
        currency_symbol="$",
        fx_rate=1590.0,
        upfront_breakdown={
            "Lagos → Houston IAH Flight": 1150.0,
            "Apartment Deposit + Non-SSN Guarantor Fee": 1950.0,
            "Initial Setup, Phone & Rideshare Buffer": 550.0,
        },
        monthly_breakdown={
            "Shared Apartment Rent (Southwest/Med Ctr)": 1050.0,
            "HEB / Fiesta Mart Groceries": 320.0,
            "Car Note / Uber & Metro Transit": 360.0,
            "Power, AC, Fiber & Mobile": 175.0,
            "Health Insurance / Copay Reserve": 165.0,
        },
        pathway_income={
            "student": 920.0,              # F-1 strictly on-campus 20-hr limit
            "job_hunter": 850.0,           # OPT / EAD contract hustle
            "relocating_with_job": 3450.0, # Net USD salary after Federal/FICA
        },
        visa_notes="Sprawling car-dependent city with steep Uber/insurance costs, strict F-1 on-campus rules, and healthcare deductibles.",
    ),
    _make_profile(
        id="dubai",
        city_name="Dubai",
        country="United Arab Emirates",
        airport_code="DXB",
        flag_emoji="🇦🇪",
        currency_code="AED",
        currency_symbol="AED ",
        fx_rate=433.0,
        upfront_breakdown={
            "Lagos → Dubai DXB Flight": 3100.0,
            "Partition / Studio Deposit + Agency Fee": 5400.0,
            "Emirates ID, Medical & SIM Setup": 1450.0,
        },
        monthly_breakdown={
            "Shared Studio / Partition Rent (Deira/Al Nahda)": 2850.0,
            "DEWA Summer AC, Chiller & Wi-Fi": 620.0,
            "Carrefour / Viva Groceries": 980.0,
            "Nol Metro Gold/Silver Transit": 350.0,
            "Visa Renewal / Remittance Reserve": 300.0,
        },
        pathway_income={
            "student": 2600.0,
            "job_hunter": 2100.0,
            "relocating_with_job": 8800.0,
        },
        visa_notes="Tax-free salary allure meets multi-cheque rent demands, scorching DEWA chiller bills, and 60-day job-seeker visa timers.",
    ),
    _make_profile(
        id="dublin",
        city_name="Dublin",
        country="Ireland",
        airport_code="DUB",
        flag_emoji="🇮🇪",
        currency_code="EUR",
        currency_symbol="€",
        fx_rate=1485.0,
        upfront_breakdown={
            "Lagos → Dublin Flight": 840.0,
            "Tenancy Security Deposit & Arrival Hostel": 1300.0,
            "IRP (Stamp) Card Fee & Rain/Winter Gear": 510.0,
        },
        monthly_breakdown={
            "Shared House Room (Commuter Belt / D15)": 1050.0,
            "Electricity, Heating & Broadband": 175.0,
            "Tesco / Lidl + Moore St Groceries": 285.0,
            "Leap Card Bus/LUAS/DART": 110.0,
            "Mobile & GP Medical Buffer": 80.0,
        },
        pathway_income={
            "student": 980.0,              # Stamp 2 20-hr term-time cap
            "job_hunter": 820.0,           # Stamp 1G job hunt survival shifts
            "relocating_with_job": 2650.0, # Critical Skills Permit net
        },
        visa_notes="Europe's fiercest Daft.ie rental crisis: 60+ applicants per room viewing, €300 IRP fees, and €60 GP visits.",
    ),
    _make_profile(
        id="sydney",
        city_name="Sydney",
        country="Australia",
        airport_code="SYD",
        flag_emoji="🇦🇺",
        currency_code="AUD",
        currency_symbol="A$",
        fx_rate=1025.0,
        upfront_breakdown={
            "Lagos → Sydney Long-Haul Flight": 2250.0,
            "4-Week Rental Bond (Escrow)": 1680.0,
            "OSHC Health Setup & Arrival Essentials": 650.0,
        },
        monthly_breakdown={
            "Shared Flat Rent (Parramatta / West)": 1680.0,
            "Woolworths / Aldi Groceries": 460.0,
            "Opal Train/Bus Cap": 210.0,
            "Power, NBN Internet & Mobile": 215.0,
        },
        pathway_income={
            "student": 1620.0,             # 48-hr per fortnight student cap
            "job_hunter": 1250.0,
            "relocating_with_job": 4200.0,
        },
        visa_notes="High hourly minimum wage offset by weekly rent billing shocks, long-haul flight costs, and 48-hour/fortnight visa caps.",
    ),
    _make_profile(
        id="kigali",
        city_name="Kigali",
        country="Rwanda",
        airport_code="KGL",
        flag_emoji="🇷🇼",
        currency_code="RWF",
        currency_symbol="RF ",
        fx_rate=1.15,
        upfront_breakdown={
            "Lagos → Kigali RwandAir Flight": 680000.0,
            "Refundable Tenancy Security Deposit": 450000.0,
            "Permit Fee, MTN Fiber & Setup": 240000.0,
        },
        monthly_breakdown={
            "Modest Apartment (Kacyiru / Kimironko)": 450000.0,
            "Kimironko Market & Simba Groceries": 210000.0,
            "Moto-Taxi & Tap&Go Transit": 85000.0,
            "CashPower Electricity, Water & 4G": 95000.0,
        },
        pathway_income={
            "student": 340000.0,
            "job_hunter": 410000.0,
            "relocating_with_job": 1350000.0,
        },
        visa_notes="Visa-on-arrival friendly East African tech hub, but landlords often benchmark expat rents to USD while local salaries pay in RWF.",
    ),
    _make_profile(
        id="amsterdam",
        city_name="Amsterdam",
        country="Netherlands",
        airport_code="AMS",
        flag_emoji="🇳🇱",
        currency_code="EUR",
        currency_symbol="€",
        fx_rate=1485.0,
        upfront_breakdown={
            "Lagos → Schiphol Flight": 650.0,
            "Refundable Tenancy Security Deposit": 2200.0,
            "IND Permit, BSN & Initial Setup": 420.0,
        },
        monthly_breakdown={
            "Shared Flat / Commuter Studio": 1100.0,
            "Groceries (Albert Heijn / Lidl)": 310.0,
            "NS / GVB Transit & Bike Upkeep": 115.0,
            "Mandatory Health Insurance & Utilities": 255.0,
        },
        pathway_income={
            "student": 950.0,
            "job_hunter": 1250.0,
            "relocating_with_job": 3450.0,
        },
        visa_notes="Strong English-speaking tech/finance market with Kennismigrant sponsorship, but severe housing shortage, mandatory Dutch health insurance (Zorgverzekering), and strict 16h/wk non-EU student work cap.",
    ),
    _make_profile(
        id="paris",
        city_name="Paris",
        country="France",
        airport_code="CDG",
        flag_emoji="🇫🇷",
        currency_code="EUR",
        currency_symbol="€",
        fx_rate=1485.0,
        upfront_breakdown={
            "Lagos → Paris CDG Flight": 620.0,
            "Refundable Dépôt de Garantie": 1750.0,
            "VLS-TS Tax Stamp, Navigo & Setup": 360.0,
        },
        monthly_breakdown={
            "Modest Studio / Colocation (Zone 2-3)": 950.0,
            "Groceries (Lidl / Carrefour / Marché)": 295.0,
            "Navigo Monthly Transit Pass": 88.0,
            "EDF Electricity, Mutuelle & Mobile": 167.0,
        },
        pathway_income={
            "student": 920.0,
            "job_hunter": 1180.0,
            "relocating_with_job": 2980.0,
        },
        visa_notes="Affordable public universities and CAF housing aid potential, but strict French guarantor (Garant / Visale) requirements and French-language dominance outside international tech hubs.",
    ),
    _make_profile(
        id="helsinki",
        city_name="Helsinki",
        country="Finland",
        airport_code="HEL",
        flag_emoji="🇫🇮",
        currency_code="EUR",
        currency_symbol="€",
        fx_rate=1485.0,
        upfront_breakdown={
            "Lagos → Helsinki Flight": 740.0,
            "Refundable Rental Security Deposit": 1600.0,
            "Migri Permit, Winter Gear & Setup": 460.0,
        },
        monthly_breakdown={
            "Student / Shared Flat (HOAS / Espoo)": 820.0,
            "Groceries (Lidl / Prisma / K-Market)": 290.0,
            "HSL AB Zone Monthly Transit Pass": 72.0,
            "Electricity, Water & Mobile": 138.0,
        },
        pathway_income={
            "student": 960.0,
            "job_hunter": 1150.0,
            "relocating_with_job": 2950.0,
        },
        visa_notes="High quality of life and 30h/wk average student work allowance, but dark sub-zero Nordic winters and Finnish-language barriers in non-tech local hiring.",
    ),
    _make_profile(
        id="doha",
        city_name="Doha",
        country="Qatar",
        airport_code="DOH",
        flag_emoji="🇶🇦",
        currency_code="QAR",
        currency_symbol="QR ",
        fx_rate=436.0,
        upfront_breakdown={
            "Lagos → Doha Hamad Int'l Flight": 2650.0,
            "Refundable Tenancy Security Deposit": 4200.0,
            "QID Medical, Fingerprints & Setup": 1150.0,
        },
        monthly_breakdown={
            "Shared Flat / Studio (Al Sadd / Bin Mahmoud)": 3600.0,
            "Groceries (Lulu / Carrefour)": 1150.0,
            "Doha Metro & Karwa Commute": 450.0,
            "Kahramaa Utilities, Cooling & Ooredoo": 520.0,
        },
        pathway_income={
            "student": 2400.0,
            "job_hunter": 3600.0,
            "relocating_with_job": 11500.0,
        },
        visa_notes="Zero personal income tax and USD-pegged Qatari Riyal, but employer-tied QID sponsorship, post-dated rent cheques, and intense summer heat.",
    ),
    _make_profile(
        id="johannesburg",
        city_name="Johannesburg",
        country="South Africa",
        airport_code="JNB",
        flag_emoji="🇿🇦",
        currency_code="ZAR",
        currency_symbol="R ",
        fx_rate=88.0,
        upfront_breakdown={
            "Lagos → OR Tambo Int'l Flight": 11500.0,
            "Refundable Rental Security Deposit": 14000.0,
            "VFS/DHA Setup & Backup Power Starter": 5500.0,
        },
        monthly_breakdown={
            "Secure Complex Flat (Midrand / Randburg)": 9200.0,
            "Groceries (Checkers / Pick n Pay)": 4200.0,
            "Gautrain, Bolt & Commute": 2300.0,
            "Prepaid Power, Fibre & Medical Aid": 3100.0,
        },
        pathway_income={
            "student": 8500.0,
            "job_hunter": 11200.0,
            "relocating_with_job": 32000.0,
        },
        visa_notes="Africa's largest financial hub with Critical Skills Visa routes, but DHA visa backlogs, mandatory private medical aid, and private-transport/security overhead.",
    ),
    _make_profile(
        id="nairobi",
        city_name="Nairobi",
        country="Kenya",
        airport_code="NBO",
        flag_emoji="🇰🇪",
        currency_code="KES",
        currency_symbol="KSh ",
        fx_rate=12.3,
        upfront_breakdown={
            "Lagos → JKIA Nairobi Flight": 82000.0,
            "Refundable Security Deposit": 55000.0,
            "eCitizen Permit, Safaricom & Setup": 28000.0,
        },
        monthly_breakdown={
            "1-Bed Apartment (Kilimani / Ruaka)": 45000.0,
            "Groceries (Naivas / Quickmart / Market)": 22000.0,
            "Matatu, Uber & Bolt Commute": 11000.0,
            "KPLC Tokens, Water, SHA & Fibre": 12000.0,
        },
        pathway_income={
            "student": 38000.0,
            "job_hunter": 52000.0,
            "relocating_with_job": 165000.0,
        },
        visa_notes="Fast-growing Silicon Savannah fintech/NGO hub with seamless M-Pesa mobile money, but foreign Class D work permits require employer sponsorship and KRA/SHA registration.",
    ),
    _make_profile(
        id="singapore",
        city_name="Singapore",
        country="Singapore",
        airport_code="SIN",
        flag_emoji="🇸🇬",
        currency_code="SGD",
        currency_symbol="S$",
        fx_rate=1185.0,
        upfront_breakdown={
            "Lagos → Changi Int'l Flight": 1050.0,
            "Refundable HDB Room Security Deposit": 1600.0,
            "MOM Pass Issuance, Stamp Duty & Setup": 550.0,
        },
        monthly_breakdown={
            "HDB Common/Master Room Rental": 1350.0,
            "Hawker Centres & FairPrice Groceries": 480.0,
            "MRT & Bus SimplyGo Transit": 135.0,
            "Utilities, Aircon Servicing & SIM": 165.0,
        },
        pathway_income={
            "student": 980.0,
            "job_hunter": 1350.0,
            "relocating_with_job": 4600.0,
        },
        visa_notes="Low income tax, world-class MRT transit, and affordable hawker food, but steep room rentals and strict MOM COMPASS Employment Pass salary thresholds.",
    ),
    _make_profile(
        id="auckland",
        city_name="Auckland",
        country="New Zealand",
        airport_code="AKL",
        flag_emoji="🇳🇿",
        currency_code="NZD",
        currency_symbol="NZ$",
        fx_rate=935.0,
        upfront_breakdown={
            "Lagos → Auckland Int'l Flight": 1650.0,
            "Refundable Tenancy Bond (4 Weeks)": 1480.0,
            "Immigration Medical, IRD & Setup": 570.0,
        },
        monthly_breakdown={
            "Flatshare Room (Mt Albert / Albany)": 1280.0,
            "Groceries (Pak'nSave / Woolworths)": 490.0,
            "AT HOP Public Transit": 195.0,
            "Power, Fibre & Mobile": 185.0,
        },
        pathway_income={
            "student": 1380.0,
            "job_hunter": 1720.0,
            "relocating_with_job": 4350.0,
        },
        visa_notes="Welcoming Commonwealth destination with Accredited Employer Work Visa (AEWV) and 20h/wk student work rights, but weekly rent billing and high imported grocery prices.",
    ),
]

FEATURED_CITIES.extend(
    _make_profile(
        id=wc.id,
        city_name=wc.city_name,
        country=wc.country,
        airport_code=wc.airport_code,
        flag_emoji=wc.flag_emoji,
        currency_code=wc.currency_code,
        currency_symbol=wc.currency_symbol,
        fx_rate=wc.fx_rate,
        upfront_breakdown={
            f"Lagos → {wc.city_name} ({wc.airport_code}) Flight": wc.flight_from_lagos,
            "Refundable Tenancy Security Deposit": wc.deposit_amount,
            f"{wc.admin_agency} Permit & Initial Setup": wc.setup_amount,
        },
        monthly_breakdown={
            f"Modest Flat ({wc.housing_districts})": wc.monthly_rent,
            f"Local Groceries & Essentials ({wc.city_name})": wc.monthly_groceries,
            f"Transit ({wc.transit_system.split('(')[0].strip()})": wc.monthly_transit,
            f"Utilities, Mobile & Healthcare": wc.monthly_utilities,
        },
        pathway_income={
            "student": wc.student_income,
            "job_hunter": wc.job_hunter_income,
            "relocating_with_job": wc.worker_income,
        },
        visa_notes=wc.visa_notes,
    )
    for wc in WORLD_COUNTRIES
)

FEATURED_CITY_MAP: Dict[str, DestinationProfile] = {c.id: c for c in FEATURED_CITIES}

# Top 10 flagship hubs previewed as cards on the home page; all 60 verified countries remain searchable.
HOME_FEATURED_IDS: Tuple[str, ...] = (
    "manchester",
    "toronto",
    "berlin",
    "houston",
    "dubai",
    "dublin",
    "sydney",
    "kigali",
    "amsterdam",
    "paris",
)
HOME_FEATURED_CITIES: List[DestinationProfile] = [
    FEATURED_CITY_MAP[cid] for cid in HOME_FEATURED_IDS if cid in FEATURED_CITY_MAP
]

DEMO_PRESETS: List[DemoPreset] = [
    DemoPreset(
        id="preset_manchester_student",
        badge="🇬🇧 UK Study Visa",
        title="Student in Manchester - ₦18M",
        subtitle="20-hr work cap vs. winter heating & rent burn",
        destination="manchester",
        starting_naira=18_000_000,
        pathway="student",
        language="english",
    ),
    DemoPreset(
        id="preset_toronto_hunter",
        badge="🇨🇦 Express Entry / OWP",
        title="Job Hunter in Toronto - ₦25M",
        subtitle="Racing C$2,040/mo burn vs. 'Canadian Experience'",
        destination="toronto",
        starting_naira=25_000_000,
        pathway="job_hunter",
        language="english",
    ),
    DemoPreset(
        id="preset_berlin_worker",
        badge="🇩🇪 EU Blue Card",
        title="Skilled Worker in Berlin - ₦14M",
        subtitle="3-month Kaution crunch + Tax Class VI + Pidgin mode",
        destination="berlin",
        starting_naira=14_000_000,
        pathway="relocating_with_job",
        language="pidgin",
    ),
]


# Direct alias lookup to featured profiles
CITY_ALIASES: Dict[str, str] = {
    "manchester": "manchester",
    "manchester, uk": "manchester",
    "manchester, united kingdom": "manchester",
    "manchester, england": "manchester",
    "uk": "manchester",
    "united kingdom": "manchester",
    "england": "manchester",
    "toronto": "toronto",
    "toronto, canada": "toronto",
    "toronto, ontario": "toronto",
    "toronto, on": "toronto",
    "canada": "toronto",
    "berlin": "berlin",
    "berlin, germany": "berlin",
    "germany": "berlin",
    "houston": "houston",
    "houston, usa": "houston",
    "houston, us": "houston",
    "houston, united states": "houston",
    "houston, texas": "houston",
    "houston, tx": "houston",
    "usa": "houston",
    "us": "houston",
    "united states": "houston",
    "america": "houston",
    "dubai": "dubai",
    "dubai, uae": "dubai",
    "dubai, united arab emirates": "dubai",
    "uae": "dubai",
    "united arab emirates": "dubai",
    "dublin": "dublin",
    "dublin, ireland": "dublin",
    "ireland": "dublin",
    "sydney": "sydney",
    "sydney, australia": "sydney",
    "sydney, nsw": "sydney",
    "australia": "sydney",
    "kigali": "kigali",
    "kigali, rwanda": "kigali",
    "rwanda": "kigali",
    "amsterdam": "amsterdam",
    "amsterdam, netherlands": "amsterdam",
    "amsterdam, holland": "amsterdam",
    "netherlands": "amsterdam",
    "holland": "amsterdam",
    "paris": "paris",
    "paris, france": "paris",
    "france": "paris",
    "helsinki": "helsinki",
    "helsinki, finland": "helsinki",
    "finland": "helsinki",
    "doha": "doha",
    "doha, qatar": "doha",
    "qatar": "doha",
    "johannesburg": "johannesburg",
    "johannesburg, south africa": "johannesburg",
    "joburg": "johannesburg",
    "south africa": "johannesburg",
    "nairobi": "nairobi",
    "nairobi, kenya": "nairobi",
    "kenya": "nairobi",
    "singapore": "singapore",
    "singapore, singapore": "singapore",
    "auckland": "auckland",
    "auckland, new zealand": "auckland",
    "new zealand": "auckland",
    "nz": "auckland",
}

for _wc in WORLD_COUNTRIES:
    for _alias in _wc.aliases:
        CITY_ALIASES.setdefault(_alias.lower(), _wc.id)


# 50+ Country Multi-Currency Offline Estimator Index:
# Tuple: (default_city, country_name, airport_code, flag, currency_code, currency_symbol, fx_to_ngn, cost_multiplier_vs_usd)
# cost_multiplier_vs_usd: 1.0 ~= $1,750/mo lean immigrant living cost in USD terms
COUNTRY_FALLBACK_INDEX: Dict[str, Tuple[str, str, str, str, str, str, float, float]] = {
    "london": ("London", "United Kingdom", "LHR", "🇬🇧", "GBP", "£", 1769.0, 1.32),
    "birmingham": ("Birmingham", "United Kingdom", "BHX", "🇬🇧", "GBP", "£", 1769.0, 0.92),
    "glasgow": ("Glasgow", "United Kingdom", "GLA", "🇬🇧", "GBP", "£", 1769.0, 0.88),
    "leeds": ("Leeds", "United Kingdom", "LBA", "🇬🇧", "GBP", "£", 1769.0, 0.90),
    "calgary": ("Calgary", "Canada", "YYC", "🇨🇦", "CAD", "C$", 951.0, 0.96),
    "vancouver": ("Vancouver", "Canada", "YVR", "🇨🇦", "CAD", "C$", 951.0, 1.25),
    "ottawa": ("Ottawa", "Canada", "YOW", "🇨🇦", "CAD", "C$", 951.0, 1.00),
    "montreal": ("Montreal", "Canada", "YUL", "🇨🇦", "CAD", "C$", 951.0, 0.88),
    "munich": ("Munich", "Germany", "MUC", "🇩🇪", "EUR", "€", 1485.0, 1.18),
    "frankfurt": ("Frankfurt", "Germany", "FRA", "🇩🇪", "EUR", "€", 1485.0, 1.08),
    "hamburg": ("Hamburg", "Germany", "HAM", "🇩🇪", "EUR", "€", 1485.0, 1.05),
    "new york": ("New York", "United States", "JFK", "🇺🇸", "USD", "$", 1590.0, 1.58),
    "atlanta": ("Atlanta", "United States", "ATL", "🇺🇸", "USD", "$", 1590.0, 1.12),
    "chicago": ("Chicago", "United States", "ORD", "🇺🇸", "USD", "$", 1590.0, 1.20),
    "dallas": ("Dallas", "United States", "DFW", "🇺🇸", "USD", "$", 1590.0, 1.12),
    "austin": ("Austin", "United States", "AUS", "🇺🇸", "USD", "$", 1590.0, 1.18),
    "portugal": ("Lisbon", "Portugal", "LIS", "🇵🇹", "EUR", "€", 1485.0, 0.82),
    "lisbon": ("Lisbon", "Portugal", "LIS", "🇵🇹", "EUR", "€", 1485.0, 0.84),
    "porto": ("Porto", "Portugal", "OPO", "🇵🇹", "EUR", "€", 1485.0, 0.74),
    "netherlands": ("Amsterdam", "Netherlands", "AMS", "🇳🇱", "EUR", "€", 1485.0, 1.22),
    "amsterdam": ("Amsterdam", "Netherlands", "AMS", "🇳🇱", "EUR", "€", 1485.0, 1.25),
    "rotterdam": ("Rotterdam", "Netherlands", "RTM", "🇳🇱", "EUR", "€", 1485.0, 1.06),
    "france": ("Paris", "France", "CDG", "🇫🇷", "EUR", "€", 1485.0, 1.15),
    "paris": ("Paris", "France", "CDG", "🇫🇷", "EUR", "€", 1485.0, 1.20),
    "spain": ("Madrid", "Spain", "MAD", "🇪🇸", "EUR", "€", 1485.0, 0.86),
    "madrid": ("Madrid", "Spain", "MAD", "🇪🇸", "EUR", "€", 1485.0, 0.88),
    "barcelona": ("Barcelona", "Spain", "BCN", "🇪🇸", "EUR", "€", 1485.0, 0.92),
    "italy": ("Milan", "Italy", "MXP", "🇮🇹", "EUR", "€", 1485.0, 0.92),
    "milan": ("Milan", "Italy", "MXP", "🇮🇹", "EUR", "€", 1485.0, 0.96),
    "rome": ("Rome", "Italy", "FCO", "🇮🇹", "EUR", "€", 1485.0, 0.88),
    "poland": ("Warsaw", "Poland", "WAW", "🇵🇱", "PLN", "zł ", 392.0, 0.68),
    "warsaw": ("Warsaw", "Poland", "WAW", "🇵🇱", "PLN", "zł ", 392.0, 0.70),
    "krakow": ("Krakow", "Poland", "KRK", "🇵🇱", "PLN", "zł ", 392.0, 0.63),
    "hungary": ("Budapest", "Hungary", "BUD", "🇭🇺", "HUF", "Ft ", 4.1, 0.62),
    "budapest": ("Budapest", "Hungary", "BUD", "🇭🇺", "HUF", "Ft ", 4.1, 0.62),
    "lithuania": ("Vilnius", "Lithuania", "VNO", "🇱🇹", "EUR", "€", 1485.0, 0.66),
    "estonia": ("Tallinn", "Estonia", "TLL", "🇪🇪", "EUR", "€", 1485.0, 0.72),
    "finland": ("Helsinki", "Finland", "HEL", "🇫🇮", "EUR", "€", 1485.0, 0.98),
    "sweden": ("Stockholm", "Sweden", "ARN", "🇸🇪", "SEK", "kr ", 146.0, 1.02),
    "stockholm": ("Stockholm", "Sweden", "ARN", "🇸🇪", "SEK", "kr ", 146.0, 1.02),
    "norway": ("Oslo", "Norway", "OSL", "🇳🇴", "NOK", "kr ", 142.0, 1.18),
    "denmark": ("Copenhagen", "Denmark", "CPH", "🇩🇰", "DKK", "kr ", 200.0, 1.18),
    "switzerland": ("Zurich", "Switzerland", "ZRH", "🇨🇭", "CHF", "CHF ", 1785.0, 1.65),
    "zurich": ("Zurich", "Switzerland", "ZRH", "🇨🇭", "CHF", "CHF ", 1785.0, 1.65),
    "belgium": ("Brussels", "Belgium", "BRU", "🇧🇪", "EUR", "€", 1485.0, 0.96),
    "austria": ("Vienna", "Austria", "VIE", "🇦🇹", "EUR", "€", 1485.0, 0.95),
    "malta": ("Valletta", "Malta", "MLA", "🇲🇹", "EUR", "€", 1485.0, 0.80),
    "cyprus": ("Nicosia", "Cyprus", "LCA", "🇨🇾", "EUR", "€", 1485.0, 0.72),
    "qatar": ("Doha", "Qatar", "DOH", "🇶🇦", "QAR", "QR ", 436.0, 0.98),
    "doha": ("Doha", "Qatar", "DOH", "🇶🇦", "QAR", "QR ", 436.0, 0.98),
    "abu dhabi": ("Abu Dhabi", "United Arab Emirates", "AUH", "🇦🇪", "AED", "AED ", 433.0, 0.95),
    "saudi": ("Riyadh", "Saudi Arabia", "RUH", "🇸🇦", "SAR", "SR ", 424.0, 0.86),
    "saudi arabia": ("Riyadh", "Saudi Arabia", "RUH", "🇸🇦", "SAR", "SR ", 424.0, 0.86),
    "riyadh": ("Riyadh", "Saudi Arabia", "RUH", "🇸🇦", "SAR", "SR ", 424.0, 0.86),
    "bahrain": ("Manama", "Bahrain", "BAH", "🇧🇭", "BHD", "BD ", 4215.0, 0.85),
    "kuwait": ("Kuwait City", "Kuwait", "KWI", "🇰🇼", "KWD", "KD ", 5160.0, 0.92),
    "turkey": ("Istanbul", "Turkey", "IST", "🇹🇷", "TRY", "₺", 44.5, 0.58),
    "istanbul": ("Istanbul", "Turkey", "IST", "🇹🇷", "TRY", "₺", 44.5, 0.58),
    "south africa": ("Johannesburg", "South Africa", "JNB", "🇿🇦", "ZAR", "R ", 88.0, 0.56),
    "johannesburg": ("Johannesburg", "South Africa", "JNB", "🇿🇦", "ZAR", "R ", 88.0, 0.56),
    "cape town": ("Cape Town", "South Africa", "CPT", "🇿🇦", "ZAR", "R ", 88.0, 0.66),
    "kenya": ("Nairobi", "Kenya", "NBO", "🇰🇪", "KES", "KSh ", 12.3, 0.48),
    "nairobi": ("Nairobi", "Kenya", "NBO", "🇰🇪", "KES", "KSh ", 12.3, 0.48),
    "ghana": ("Accra", "Ghana", "ACC", "🇬🇭", "GHS", "GH₵", 104.0, 0.46),
    "accra": ("Accra", "Ghana", "ACC", "🇬🇭", "GHS", "GH₵", 104.0, 0.46),
    "mauritius": ("Port Louis", "Mauritius", "MRU", "🇲🇺", "MUR", "Rs ", 34.5, 0.55),
    "egypt": ("Cairo", "Egypt", "CAI", "🇪🇬", "EGP", "E£", 32.0, 0.38),
    "morocco": ("Casablanca", "Morocco", "CMN", "🇲🇦", "MAD", "DH ", 159.0, 0.50),
    "japan": ("Tokyo", "Japan", "NRT", "🇯🇵", "JPY", "¥", 10.5, 0.94),
    "tokyo": ("Tokyo", "Japan", "NRT", "🇯🇵", "JPY", "¥", 10.5, 0.96),
    "south korea": ("Seoul", "South Korea", "ICN", "🇰🇷", "KRW", "₩", 1.14, 0.88),
    "seoul": ("Seoul", "South Korea", "ICN", "🇰🇷", "KRW", "₩", 1.14, 0.88),
    "singapore": ("Singapore", "Singapore", "SIN", "🇸🇬", "SGD", "S$", 1185.0, 1.45),
    "malaysia": ("Kuala Lumpur", "Malaysia", "KUL", "🇲🇾", "MYR", "RM ", 358.0, 0.50),
    "kuala lumpur": ("Kuala Lumpur", "Malaysia", "KUL", "🇲🇾", "MYR", "RM ", 358.0, 0.50),
    "china": ("Shanghai", "China", "PVG", "🇨🇳", "CNY", "¥", 220.0, 0.68),
    "india": ("Bengaluru", "India", "BLR", "🇮🇳", "INR", "₹", 18.8, 0.38),
    "melbourne": ("Melbourne", "Australia", "MEL", "🇦🇺", "AUD", "A$", 1025.0, 1.08),
    "brisbane": ("Brisbane", "Australia", "BNE", "🇦🇺", "AUD", "A$", 1025.0, 0.98),
    "new zealand": ("Auckland", "New Zealand", "AKL", "🇳🇿", "NZD", "NZ$", 935.0, 1.02),
    "auckland": ("Auckland", "New Zealand", "AKL", "🇳🇿", "NZD", "NZ$", 935.0, 1.02),
    "brazil": ("São Paulo", "Brazil", "GRU", "🇧🇷", "BRL", "R$", 275.0, 0.54),
    "mexico": ("Mexico City", "Mexico", "MEX", "🇲🇽", "MXN", "MX$", 79.0, 0.58),
}


_COUNTRY_BASELINES: Dict[str, Tuple[str, str, str, str, str, str, float, float]] = {
    "united kingdom": ("London", "United Kingdom", "LHR", "🇬🇧", "GBP", "£", 1769.0, 1.05),
    "uk": ("London", "United Kingdom", "LHR", "🇬🇧", "GBP", "£", 1769.0, 1.05),
    "great britain": ("London", "United Kingdom", "LHR", "🇬🇧", "GBP", "£", 1769.0, 1.05),
    "england": ("London", "United Kingdom", "LHR", "🇬🇧", "GBP", "£", 1769.0, 1.05),
    "scotland": ("Edinburgh", "United Kingdom", "EDI", "🇬🇧", "GBP", "£", 1769.0, 0.94),
    "wales": ("Cardiff", "United Kingdom", "CWL", "🇬🇧", "GBP", "£", 1769.0, 0.88),
    "northern ireland": ("Belfast", "United Kingdom", "BFS", "🇬🇧", "GBP", "£", 1769.0, 0.86),
    "united states": ("Houston", "United States", "IAH", "🇺🇸", "USD", "$", 1590.0, 1.10),
    "united states of america": ("Houston", "United States", "IAH", "🇺🇸", "USD", "$", 1590.0, 1.10),
    "usa": ("Houston", "United States", "IAH", "🇺🇸", "USD", "$", 1590.0, 1.10),
    "us": ("Houston", "United States", "IAH", "🇺🇸", "USD", "$", 1590.0, 1.10),
    "america": ("Houston", "United States", "IAH", "🇺🇸", "USD", "$", 1590.0, 1.10),
    "canada": ("Toronto", "Canada", "YYZ", "🇨🇦", "CAD", "C$", 951.0, 1.02),
    "germany": ("Berlin", "Germany", "BER", "🇩🇪", "EUR", "€", 1485.0, 1.02),
    "deutschland": ("Berlin", "Germany", "BER", "🇩🇪", "EUR", "€", 1485.0, 1.02),
    "ireland": ("Dublin", "Ireland", "DUB", "🇮🇪", "EUR", "€", 1485.0, 1.15),
    "australia": ("Sydney", "Australia", "SYD", "🇦🇺", "AUD", "A$", 1025.0, 1.08),
    "united arab emirates": ("Dubai", "United Arab Emirates", "DXB", "🇦🇪", "AED", "AED ", 433.0, 0.98),
    "uae": ("Dubai", "United Arab Emirates", "DXB", "🇦🇪", "AED", "AED ", 433.0, 0.98),
    "rwanda": ("Kigali", "Rwanda", "KGL", "🇷🇼", "RWF", "RWF ", 1.15, 0.42),
    "holland": ("Amsterdam", "Netherlands", "AMS", "🇳🇱", "EUR", "€", 1485.0, 1.22),
    "tbilisi": ("Tbilisi", "Georgia", "TBS", "🇬🇪", "GEL", "₾", 580.0, 0.56),
}

# Full sub-national region names that unambiguously identify a country when used
# either standalone or as a comma-separated qualifier (e.g. "Indiana", "Paris, Texas", "London, Ontario").
_REGION_TO_COUNTRY_KEY: Dict[str, str] = {
    # US States (excluding "georgia" which is ambiguous standalone; handled separately as qualifier)
    "alabama": "united states",
    "alaska": "united states",
    "arizona": "united states",
    "arkansas": "united states",
    "california": "united states",
    "colorado": "united states",
    "connecticut": "united states",
    "delaware": "united states",
    "florida": "united states",
    "hawaii": "united states",
    "idaho": "united states",
    "illinois": "united states",
    "indiana": "united states",
    "iowa": "united states",
    "kansas": "united states",
    "kentucky": "united states",
    "louisiana": "united states",
    "maine": "united states",
    "maryland": "united states",
    "massachusetts": "united states",
    "michigan": "united states",
    "minnesota": "united states",
    "mississippi": "united states",
    "missouri": "united states",
    "montana": "united states",
    "nebraska": "united states",
    "nevada": "united states",
    "new hampshire": "united states",
    "new jersey": "united states",
    "new mexico": "united states",
    "new york state": "united states",
    "north carolina": "united states",
    "north dakota": "united states",
    "ohio": "united states",
    "oklahoma": "united states",
    "oregon": "united states",
    "pennsylvania": "united states",
    "rhode island": "united states",
    "south carolina": "united states",
    "south dakota": "united states",
    "tennessee": "united states",
    "texas": "united states",
    "utah": "united states",
    "vermont": "united states",
    "virginia": "united states",
    "washington": "united states",
    "west virginia": "united states",
    "wisconsin": "united states",
    "wyoming": "united states",
    "district of columbia": "united states",
    # Canadian Provinces & Territories
    "ontario": "canada",
    "quebec": "canada",
    "british columbia": "canada",
    "alberta": "canada",
    "manitoba": "canada",
    "saskatchewan": "canada",
    "nova scotia": "canada",
    "new brunswick": "canada",
    "newfoundland": "canada",
    "newfoundland and labrador": "canada",
    "prince edward island": "canada",
    # Australian States
    "new south wales": "australia",
    "queensland": "australia",
    "western australia": "australia",
    "south australia": "australia",
    "tasmania": "australia",
}

# Short state/province codes and ambiguous region names ONLY valid as qualifiers
# (i.e. after a comma, like "Paris, TX", "London, ON", "Atlanta, Georgia").
_QUALIFIER_ONLY_TO_COUNTRY_KEY: Dict[str, str] = {
    "georgia": "united states",
    "victoria": "australia",
    # US 2-letter postal abbreviations
    "al": "united states", "ak": "united states", "az": "united states", "ar": "united states",
    "ca": "united states", "co": "united states", "ct": "united states", "de": "united states",
    "dc": "united states", "fl": "united states", "ga": "united states", "hi": "united states",
    "id": "united states", "il": "united states", "in": "united states", "ia": "united states",
    "ks": "united states", "ky": "united states", "la": "united states", "me": "united states",
    "md": "united states", "ma": "united states", "mi": "united states", "mn": "united states",
    "ms": "united states", "mo": "united states", "mt": "united states", "ne": "united states",
    "nv": "united states", "nh": "united states", "nj": "united states", "nm": "united states",
    "ny": "united states", "nc": "united states", "nd": "united states", "oh": "united states",
    "ok": "united states", "or": "united states", "pa": "united states", "ri": "united states",
    "sc": "united states", "sd": "united states", "tn": "united states", "tx": "united states",
    "ut": "united states", "vt": "united states", "va": "united states", "wa": "united states",
    "wv": "united states", "wi": "united states", "wy": "united states",
    # Canadian 2-letter province abbreviations
    "on": "canada", "qc": "canada", "bc": "canada", "ab": "canada",
    "mb": "canada", "sk": "canada", "ns": "canada", "nb": "canada",
    "nl": "canada", "pe": "canada",
    # Australian state abbreviations
    "nsw": "australia", "vic": "australia", "qld": "australia", "sa": "australia", "tas": "australia",
}

# Bare single-token destination names that collide across countries/regions and must not
# silently resolve to one country without a qualifier.
AMBIGUOUS_SINGLE_DESTINATIONS: Dict[str, str] = {
    "georgia": "Georgia, USA or Tbilisi, Georgia",
    "springfield": "Springfield, IL / MA / MO (USA)",
    "victoria": "Victoria, BC (Canada) or Victoria (Australia)",
    "alexandria": "Alexandria, Egypt or Alexandria, VA (USA)",
    "cambridge": "Cambridge, UK or Cambridge, MA (USA)",
    "richmond": "Richmond, UK / VA (USA) / BC (Canada)",
    "hamilton": "Hamilton, Ontario (Canada) or Hamilton (New Zealand)",
}


def _normalize_segment(text: str) -> str:
    """Normalize a single destination segment: lowercase, trim punctuation, collapse spaces."""
    cleaned = text.strip().lower()
    # Collapse dotted abbreviations like "u.s.a." -> "usa", "u.k." -> "uk"
    cleaned = re.sub(r"\b(?:[a-z]\.){2,}", lambda m: m.group(0).replace(".", ""), cleaned)
    # Strip leading/trailing punctuation and collapse internal whitespace
    cleaned = re.sub(r"^[\s.,!?;:()\[\]\"'-]+|[\s.,!?;:()\[\]\"'-]+$", "", cleaned)
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned


def _split_destination_parts(query: str) -> Tuple[List[str], List[str]]:
    """
    Split a raw destination string into display-friendly raw parts and normalized parts.
    Supports comma, semicolon, slash, pipe, and spaced-dash delimiters.
    """
    unified = re.sub(r"\s+[-– - ]\s+|[;/|]", ",", query.strip())
    raw_parts: List[str] = []
    norm_parts: List[str] = []
    for chunk in unified.split(","):
        norm = _normalize_segment(chunk)
        if not norm:
            continue
        display = re.sub(r"^[\s.,!?;:()\[\]\"'-]+|[\s.,!?;:()\[\]\"'-]+$", "", chunk.strip())
        display = re.sub(r"\s+", " ", display)
        raw_parts.append(display or norm)
        norm_parts.append(norm)
    return raw_parts, norm_parts


def _resolve_country_qualifier(token: str) -> Optional[Tuple[str, str, str, str, str, str, float, float]]:
    """Resolve an exact country, state, or province qualifier token to a country baseline tuple."""
    if token in _COUNTRY_BASELINES:
        return _COUNTRY_BASELINES[token]
    if token in COUNTRY_FALLBACK_INDEX:
        return COUNTRY_FALLBACK_INDEX[token]
    if token in _REGION_TO_COUNTRY_KEY:
        return _COUNTRY_BASELINES[_REGION_TO_COUNTRY_KEY[token]]
    if token in _QUALIFIER_ONLY_TO_COUNTRY_KEY:
        return _COUNTRY_BASELINES[_QUALIFIER_ONLY_TO_COUNTRY_KEY[token]]
    return None


def slugify_destination(text: str) -> str:
    clean = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return clean or "custom-city"


def lookup_curated_city(query: str) -> Optional[DestinationProfile]:
    """
    Exact, punctuation- and whitespace-normalized lookup against featured cities and explicit aliases.
    Never uses unrestricted substring matching, so qualified inputs like 'Manchester, NH' do not
    falsely match Manchester, UK.
    """
    _, norm_parts = _split_destination_parts(query)
    if not norm_parts:
        return None

    full_key = ", ".join(norm_parts)
    if full_key in FEATURED_CITY_MAP:
        return FEATURED_CITY_MAP[full_key]
    if full_key in CITY_ALIASES:
        return FEATURED_CITY_MAP[CITY_ALIASES[full_key]]

    # Also support space-separated single-string exact match without comma (e.g. "united kingdom")
    joined_space = " ".join(norm_parts)
    if joined_space in FEATURED_CITY_MAP:
        return FEATURED_CITY_MAP[joined_space]
    if joined_space in CITY_ALIASES:
        return FEATURED_CITY_MAP[CITY_ALIASES[joined_space]]

    return None


def _round_nice(val: float) -> float:
    if val >= 100_000:
        return round(val / 5000.0) * 5000.0
    if val >= 10_000:
        return round(val / 500.0) * 500.0
    if val >= 1_000:
        return round(val / 25.0) * 25.0
    return round(val / 5.0) * 5.0


def build_fallback_destination_profile(query: str) -> DestinationProfile:
    """
    Deterministic multi-country fallback resolver for ANY custom city/country string.
    Prioritizes exact matches, explicit aliases, and country/state/province qualifiers.
    Never uses unrestricted substring matching (so 'Indiana' never matches 'India',
    'Paris, Texas' never matches 'Paris, France', and 'London, Ontario' never matches 'London, UK').
    """
    curated = lookup_curated_city(query)
    if curated:
        return curated

    raw_parts, norm_parts = _split_destination_parts(query)
    matched: Optional[Tuple[str, str, str, str, str, str, float, float]] = None
    ambiguous_hint: Optional[str] = None
    explicit_city_name: Optional[str] = None

    if len(norm_parts) >= 2:
        # Qualifier-first resolution: inspect trailing qualifiers (e.g. country, state, province)
        # from right to left so "Paris, Texas, USA" or "London, Ontario" resolves the region first.
        qualifier_entry: Optional[Tuple[str, str, str, str, str, str, float, float]] = None
        for q_token in reversed(norm_parts[1:]):
            qualifier_entry = _resolve_country_qualifier(q_token)
            if qualifier_entry:
                break

        primary_token = norm_parts[0]
        primary_display = raw_parts[0].title()

        if qualifier_entry:
            q_country = qualifier_entry[1]
            # Only use city-level entry if its country agrees with the explicit qualifier
            city_entry = COUNTRY_FALLBACK_INDEX.get(primary_token)
            if city_entry and city_entry[1].lower() == q_country.lower():
                matched = city_entry
            else:
                matched = qualifier_entry
                # Derive city-specific airport code if city differs from country default city
                if primary_token != qualifier_entry[0].lower():
                    letters = re.sub(r"[^A-Za-z]", "", primary_display).upper()
                    custom_airport = (letters[:3] if len(letters) >= 3 else (letters + "XXX")[:3])
                    matched = (
                        primary_display,
                        qualifier_entry[1],
                        custom_airport,
                        qualifier_entry[3],
                        qualifier_entry[4],
                        qualifier_entry[5],
                        qualifier_entry[6],
                        qualifier_entry[7],
                    )
            explicit_city_name = primary_display
        else:
            # Unknown qualifier: do NOT fall back to matching primary city against a different country
            matched = None
    elif len(norm_parts) == 1:
        token = norm_parts[0]
        if token in AMBIGUOUS_SINGLE_DESTINATIONS:
            ambiguous_hint = AMBIGUOUS_SINGLE_DESTINATIONS[token]
            matched = None
        elif token in COUNTRY_FALLBACK_INDEX:
            matched = COUNTRY_FALLBACK_INDEX[token]
        elif token in _COUNTRY_BASELINES:
            matched = _COUNTRY_BASELINES[token]
        elif token in _REGION_TO_COUNTRY_KEY:
            base = _COUNTRY_BASELINES[_REGION_TO_COUNTRY_KEY[token]]
            display_region = raw_parts[0].title()
            letters = re.sub(r"[^A-Za-z]", "", display_region).upper()
            region_airport = (letters[:3] if len(letters) >= 3 else (letters + "XXX")[:3])
            matched = (
                display_region,
                base[1],
                region_airport,
                base[3],
                base[4],
                base[5],
                base[6],
                base[7],
            )
            explicit_city_name = display_region

    if matched:
        default_city, country, airport, flag, curr_code, curr_sym, fx_ngn, mult = matched
        city_name = explicit_city_name or default_city
        if city_name.lower() == country.lower():
            city_name = default_city
        visa_notes = (
            f"Relocating to {city_name}, {country} demands upfront housing deposits, "
            f"local permit compliance, and FX discipline against Naira swings."
        )
    elif ambiguous_hint:
        city_name = raw_parts[0].title() if raw_parts else "Global Hub"
        country = "Specify Country / State"
        letters = re.sub(r"[^A-Za-z]", "", city_name).upper()
        airport = (letters[:3] if len(letters) >= 3 else (letters + "XXX")[:3])
        flag = "🌍"
        curr_code = "USD"
        curr_sym = "$"
        fx_ngn = 1590.0
        mult = 0.85
        visa_notes = (
            f"Ambiguous destination '{city_name}' could refer to {ambiguous_hint}. "
            f"Add a country or state qualifier for exact local currency and costs; using a neutral USD baseline estimate."
        )
    else:
        city_name = raw_parts[0].title() if raw_parts else "Global Hub"
        country = raw_parts[-1].title() if len(raw_parts) >= 2 else city_name
        letters = re.sub(r"[^A-Za-z]", "", city_name).upper()
        airport = (letters[:3] if len(letters) >= 3 else (letters + "XXX")[:3])
        flag = "🌍"
        curr_code = "USD"
        curr_sym = "$"
        fx_ngn = 1590.0
        mult = 0.85
        visa_notes = (
            f"Estimated baseline for {city_name}, {country} (neutral USD proxy). "
            f"Verify local visa fees, housing deposits, and currency rates before planning."
        )

    # Convert USD-equivalent baseline ($1,750/mo @ mult=1.0) into local currency via NGN parity
    usd_to_local = 1590.0 / fx_ngn
    monthly_target = 1750.0 * mult * usd_to_local

    rent = _round_nice(monthly_target * 0.54)
    groceries = _round_nice(monthly_target * 0.19)
    utilities = _round_nice(monthly_target * 0.11)
    transit = _round_nice(monthly_target * 0.08)
    statutory = _round_nice(monthly_target * 0.08)

    flight_usd = 980.0 if mult >= 0.7 else 740.0
    flight_local = _round_nice(flight_usd * usd_to_local)
    deposit_local = _round_nice(rent * 2.2)
    setup_local = _round_nice(340.0 * mult * usd_to_local)

    monthly_sum = rent + groceries + utilities + transit + statutory

    return _make_profile(
        id=slugify_destination(f"{city_name}-{country}"),
        city_name=city_name,
        country=country,
        airport_code=airport,
        flag_emoji=flag,
        currency_code=curr_code,
        currency_symbol=curr_sym,
        fx_rate=fx_ngn,
        upfront_breakdown={
            f"Lagos → {city_name} Flight & Luggage": flight_local,
            "Rent Deposit & Agency / Bond": deposit_local,
            "Arrival Setup, Permit & Weather Gear": setup_local,
        },
        monthly_breakdown={
            "Shared / Modest Apartment Rent": rent,
            "Power, Heating/AC & Internet": utilities,
            "Supermarket & African Groceries": groceries,
            "Public Transit & Commute": transit,
            "Healthcare, Tax & Mobile": statutory,
        },
        pathway_income={
            "student": _round_nice(monthly_sum * 0.62),
            "job_hunter": _round_nice(monthly_sum * 0.44),
            "relocating_with_job": _round_nice(monthly_sum * 1.48),
        },
        visa_notes=visa_notes,
        is_custom=True,
    )


def get_fallback_shock_event(
    profile: DestinationProfile,
    month: int,
    pathway: PathwayType,
    language: LanguageType,
    seen_titles: List[str],
) -> ShockEvent:
    """
    Rich 12-month country-scaled fallback shock generator (supports ANY currency & city,
    in both Plain English and Nigerian Pidgin) so live demos never break even offline.
    """
    sym = profile.currency_symbol
    burn = profile.monthly_burn_local
    city = profile.city_name
    country = profile.country
    is_pidgin = language == "pidgin"

    def amt(ratio: float) -> float:
        raw = burn * ratio
        if raw >= 50_000:
            return float(round(raw / 1000.0) * 1000)
        if raw >= 5_000:
            return float(round(raw / 100.0) * 100)
        if raw >= 500:
            return float(round(raw / 10.0) * 10)
        return float(max(15, round(raw / 5.0) * 5))

    def fmt(val: float) -> str:
        return f"{sym}{val:,.0f}"

    templates = [
        # Month 1: Paperwork / Tax / Registration Delay
        {
            "title_en": f"{city} Registration & Tax ID Bottleneck",
            "title_pg": f"{city} Paperwork & Tax Number Wahala",
            "category": "Visa & Bureaucracy",
            "severity": "high",
            "brain_en": f"Factoring {country} Arrival Bureaucracy • Month {month} Onboarding • Cash Liquidity",
            "brain_pg": f"Real {country} Paperwork Matter • Month {month} Settling • Cash Balance",
            "nar_en": (
                f"Welcome to {city}! Your local address registration and tax/social number appointment is backed up for 5 weeks. "
                f"Without it, banks freeze full account perks and employers withhold emergency deductions."
            ),
            "nar_pg": (
                f"Welcome to {city}! Appointment to collect your local registration and tax number don jam 5 weeks queue. "
                f"Without am, local bank and payroll go hold your money tight."
            ),
            "choices": [
                ("A", "Pay Relocation Fixer", "Book express compliance agent", -amt(0.24), 0.0, 4,
                 f"Paid {fmt(amt(0.24))} to fast-track {city} paperwork."),
                ("B", "Camp Refresh Portal at 5 AM", "Zero cost, sleepless mornings", -amt(0.04), 0.0, 18,
                 "Snagged a cancellation slot at 5:14 AM after brutal sleepless nights."),
                ("C", "Wait Out the Queue", "Risk emergency deductions next cycle", -amt(0.16), 0.0, 11,
                 "Waited in queue and absorbed temporary administrative fees."),
            ],
            "choices_pg": [
                ("A", "Pay Express Paperwork Agent", "Fast-track appointment sharply", -amt(0.24), 0.0, 4,
                 f"You pay {fmt(amt(0.24))} clear {city} paperwork sharply."),
                ("B", "Wake 5 AM Refresh Govt Portal", "Almost free, heavy sleepless nights", -amt(0.04), 0.0, 18,
                 "You catch cancellation slot 5:14 AM after strong eye-red nights."),
                ("C", "Wait Out the Normal Queue", "Risk temporary payroll tax cut next cycle", -amt(0.16), 0.0, 11,
                 "You wait inside queue and carry small temporary admin fees."),
            ],
        },
        # Month 2: Black Tax / Naira Dip Emergency
        {
            "title_en": "Urgent Lagos Family Medical & FX Dip",
            "title_pg": "Urgent Billing From Naija + Naira Drop",
            "category": "FX & Black Tax",
            "severity": "high",
            "brain_en": f"Factoring NGN/{profile.currency_code} Volatility • Diaspora Remittance Pressure • Month {month}",
            "brain_pg": f"NGN/{profile.currency_code} FX Swing • Home Support Pressure • Month {month}",
            "nar_en": (
                f"Your WhatsApp rings at 2 AM - an urgent family hospital deposit is needed back in Nigeria. "
                f"Everyone assumes that because you just landed in {country}, you're already printing {profile.currency_code}."
            ),
            "nar_pg": (
                f"WhatsApp call enter 2 AM - urgent hospital deposit show for house for Naija. "
                f"Everybody believe say since you don enter {country}, you don dey pluck {profile.currency_code} for tree."
            ),
            "choices": [
                ("A", "Send the Full Remittance", "Protect family, dent your runway", -amt(0.34), 0.0, -4,
                 f"Wired {fmt(amt(0.34))} home; family relieved, bank account bleeding."),
                ("B", "Send Half & Explain Your Reality", "Set tough diaspora boundaries", -amt(0.17), 0.0, 12,
                 "Sent half and endured awkward family group-chat guilt."),
                ("C", "Say You're Flat Broke Right Now", "Zero cash out, heavy emotional toll", 0.0, 0.0, 23,
                 "Held onto your cash buffer, but guilt spiked your stress."),
            ],
            "choices_pg": [
                ("A", "Send Everything Dem Ask", "Ease home sharply, reduce your cash buffer", -amt(0.34), 0.0, -4,
                 f"You send {fmt(amt(0.34))} go home; family happy, bank balance drop."),
                ("B", "Send Half & Explain Your Real Situation", "Set firm diaspora boundary", -amt(0.17), 0.0, 12,
                 "You send half and manage family group-chat pressure gently."),
                ("C", "Tell Dem Cash Never Balance Right Now", "Save full money, carry heavy chest guilt", 0.0, 0.0, 23,
                 "You protect your cash buffer, though emotional worry push stress up."),
            ],
        },
        # Month 3: Severe Weather / Utility Surge
        {
            "title_en": f"{city} Utility & Climate Bill Shock",
            "title_pg": f"{city} Light & Weather Bill Shock",
            "category": "Weather & Health",
            "severity": "moderate",
            "brain_en": f"Factoring {city} Seasonal Tariff Spike • Energy Meter Reconciliation • Health Risk",
            "brain_pg": f"{city} Weather Bill Jump • Meter Reading Matter • Health Balance",
            "nar_en": (
                f"The temperature shift in {city} hit hard, and your utility provider just sent an estimated bill adjustment "
                f"of {fmt(amt(0.30))}. Cutting power usage risks getting sick before work/classes."
            ),
            "nar_pg": (
                f"Weather for {city} change face, and utility company just drop heavy {fmt(amt(0.30))} bill for your neck. "
                f"If you off heater/AC finish, cold or sickness fit bench you."
            ),
            "choices": [
                ("A", "Clear the Full Utility Bill", "Stay healthy & warm/cool", -amt(0.30), 0.0, -5,
                 "Paid the utility adjustment in full and slept comfortably."),
                ("B", "Ration Hours & Layer Up Indoors", "Slash bill in half, uncomfortable nights", -amt(0.14), 0.0, 14,
                 "Rationed energy hours relentlessly to protect your savings."),
                ("C", "Dispute Meter & Delay Payment", "Risk late surcharge", -amt(0.08), 0.0, 19,
                 "Disputed the estimate; saved cash now at high anxiety cost."),
            ],
            "choices_pg": [
                ("A", "Pay the Utility Bill Complete", "Stay warm/cool and protect health", -amt(0.30), 0.0, -5,
                 "You settle utility adjustment completely and sleep comfortably."),
                ("B", "Time Heater/AC Hours & Wear Layers", "Cut bill half, manage tough nights", -amt(0.14), 0.0, 14,
                 "You ration power strictly to guard your remaining savings."),
                ("C", "Contest Meter Bill & Delay Small", "Risk small late fee with high anxiety", -amt(0.08), 0.0, 19,
                 "You challenge the estimate; save cash today with heavy mind stress."),
            ],
        },
        # Month 4: Work / Hustle Opportunity vs Burnout
        {
            "title_en": (
                f"Grueling Weekend Night-Shift Offer in {city}"
                if pathway != "relocating_with_job"
                else f"Unpaid Probation Crunch & Cert Upgrade in {city}"
            ),
            "title_pg": (
                f"Weekend Night-Shift Hustle Show for {city}"
                if pathway != "relocating_with_job"
                else f"Heavy Probation Overtime & Exam Wahala for {city}"
            ),
            "category": "Work & Hustle",
            "severity": "high",
            "brain_en": f"Factoring {country} Labor Rules • Pathway: {pathway.replace('_', ' ').title()} • Burnout Threshold",
            "brain_pg": f"{country} Work Rules • Hustle & Burnout Balance",
            "nar_en": (
                f"A contact in {city} offers extra legal shifts that boost monthly income by {fmt(amt(0.26))}/mo, "
                f"but the commute is brutal and you'll barely sleep 5 hours a night."
                if pathway != "relocating_with_job"
                else f"Your manager hints that clearing probation smoothly requires getting a local certification ({fmt(amt(0.28))}) and pulling late sprints."
            ),
            "nar_pg": (
                f"One Naija connect for {city} plug you extra legal shift wey go add {fmt(amt(0.26))} every month, "
                f"but na night waka and sleep go scarce well-well."
                if pathway != "relocating_with_job"
                else f"Your oga for office give signal say to pass probation clean, you need local certification ({fmt(amt(0.28))}) plus overtime."
            ),
            "choices": (
                [
                    ("A", "Take the Extra Shifts", f"Unlock +{fmt(amt(0.26))}/mo income, heavy fatigue", amt(0.12), amt(0.26), 22,
                     f"Locked in +{fmt(amt(0.26))}/mo extra income at a steep sleep cost."),
                    ("B", "Take Occasional Cover Shifts Only", "One-off cash boost, moderate stress", amt(0.22), 0.0, 10,
                     f"Picked up weekend cover shifts for a {fmt(amt(0.22))} boost."),
                    ("C", "Protect Your Rest & Focus", "No extra cash, preserve sanity", 0.0, 0.0, -7,
                     "Declined the grind to protect your mental health and focus."),
                ]
                if pathway != "relocating_with_job"
                else [
                    ("A", "Pay for Fast-Track Certification", "Secure job standing & bonus shot", -amt(0.28), amt(0.12), 10,
                     "Invested in local certification and impressed leadership."),
                    ("B", "Self-Study Nights & Grind Overtime", "Save cash, severe burnout risk", -amt(0.05), 0.0, 24,
                     "Pulled 65-hour weeks to pass probation without spending cash."),
                    ("C", "Push Back on Unpaid Sprints", "Protect work-life balance, career tension", 0.0, 0.0, 8,
                     "Maintained boundaries, though office politics stayed tense."),
                ]
            ),
            "choices_pg": (
                [
                    ("A", "Grab the Extra Night Shifts", f"Add +{fmt(amt(0.26))}/mo steady pay, heavy tiredness", amt(0.12), amt(0.26), 22,
                     f"You lock +{fmt(amt(0.26))}/mo extra income, though sleep scarce well."),
                    ("B", "Do Weekend Cover Shifts Only", "One-time cash boost, moderate stress", amt(0.22), 0.0, 10,
                     f"You collect weekend cover shift for quick {fmt(amt(0.22))} boost."),
                    ("C", "Guard Your Sleep & School/Job Focus", "Zero extra pay, preserve head peace", 0.0, 0.0, -7,
                     "You turn down overload to protect health and main goals."),
                ]
                if pathway != "relocating_with_job"
                else [
                    ("A", "Pay Fast-Track Local Certification", "Secure probation & bonus raise", -amt(0.28), amt(0.12), 10,
                     "You invest inside local certification and impress management."),
                    ("B", "Night Self-Study & Heavy Overtime", "Save money now, high burnout risk", -amt(0.05), 0.0, 24,
                     "You grind 65-hour weeks pass probation without dropping big cash."),
                    ("C", "Set Boundary on Unpaid Overtime", "Guard health, small office tension", 0.0, 0.0, 8,
                     "You hold work-life balance firm despite small office grumbling."),
                ]
            ),
        },
        # Month 5: Housing / Landlord / Municipal Levy Shock
        {
            "title_en": f"Surprise Municipal Levy & Shared Flat Dispute",
            "title_pg": f"Landlord & Local Council Bill Jam You",
            "category": "Housing & Bills",
            "severity": "critical",
            "brain_en": f"Factoring {city} Tenancy Laws • Municipal Tax Rules • Emergency Cash Ratio",
            "brain_pg": f"{city} Tenancy Rules • Council Charge • Emergency Buffer",
            "nar_en": (
                f"A flatmate suddenly moves out AND an official municipal/service charge letter lands demanding "
                f"{fmt(amt(0.38))} within 14 days to avoid debt collection."
            ),
            "nar_pg": (
                f"Your flatmate pack commot sharply AND council/service charge letter drop say make una pay "
                f"{fmt(amt(0.38))} under 14 days before bailiff enter matter."
            ),
            "choices": [
                ("A", "Pay Your Share + Cover Gap Cleanly", "Zero credit/tenancy risk, big cash hit", -amt(0.38), 0.0, 6,
                 "Settled the housing shortfall immediately to protect your record."),
                ("B", "Sublet Room Fast & Negotiate Plan", "Cut cost via frantic vetting", -amt(0.16), 0.0, 17,
                 "Found an emergency replacement flatmate after frantic viewings."),
                ("C", "Move to a Cheaper Farther Suburb", "Moving hassle now, lower stress later", -amt(0.26), amt(0.08), 20,
                 "Relocated farther out; exhausting move but freed up monthly margin."),
            ],
            "choices_pg": [
                ("A", "Pay Share & Cover Gap Cleanly", "Protect credit and house record cleanly", -amt(0.38), 0.0, 6,
                 "You settle the house shortfall fast so record stay spotless."),
                ("B", "Find Fast Replacement Flatmate", "Cut bill sharply through quick vetting", -amt(0.16), 0.0, 17,
                 "You replace departed flatmate sharply after rushed viewings."),
                ("C", "Pack Move Go Cheaper Far Suburb", "Tough move now, more monthly breathing space", -amt(0.26), amt(0.08), 20,
                 "Exhausting move out of town, though monthly margin ease up."),
            ],
        },
        # Month 6: Mid-Year Dental / Medical Out-of-Pocket
        {
            "title_en": f"Cracked Tooth & {city} Out-of-Pocket Clinic Bill",
            "title_pg": f"Toothache & {city} Hospital Deposit Wahala",
            "category": "Weather & Health",
            "severity": "high",
            "brain_en": f"Factoring {country} Healthcare Copays • Mid-Year Fatigue • Month {month} Resilience",
            "brain_pg": f"{country} Clinic Out-of-Pocket • Mid-Year Strength • Month {month}",
            "nar_en": (
                f"Halfway through Year 1, acute dental pain strikes. Public waitlists in {city} take months, "
                f"while a private urgent clinic quotes {fmt(amt(0.32))} upfront."
            ),
            "nar_pg": (
                f"Month 6 don reach and wicked toothache hold you for night. Government clinic queue na months, "
                f"and private clinic for {city} quote {fmt(amt(0.32))} sharp-sharp."
            ),
            "choices": [
                ("A", "Pay Private Clinic Immediately", "Instant relief, wallet hurts", -amt(0.32), 0.0, -8,
                 "Treated same day at private clinic; pain gone, stress dropped."),
                ("B", "Teaching Hospital + Painkillers", "Cheaper treatment, long painful wait", -amt(0.11), 0.0, 16,
                 "Queued at university dental clinic on painkillers for two weeks."),
                ("C", "Endure Pain & Tough It Out", "Dangerous gamble on your health", -amt(0.03), 0.0, 26,
                 "Survived on pharmacy painkillers, pushing stress toward redline."),
            ],
            "choices_pg": [
                ("A", "Pay Private Clinic Sharp-Sharp", "Pain disappear fast, wallet feel am", -amt(0.32), 0.0, -8,
                 "You get same-day private dental care; pain vanish and stress drop."),
                ("B", "Use University Dental Clinic & Painkillers", "Cheaper bill, tough two-week queue", -amt(0.11), 0.0, 16,
                 "You manage teaching hospital wait on painkillers for two weeks."),
                ("C", "Bear Pain Manage Pharmacy Drugs", "Dangerous health gamble to save money", -amt(0.03), 0.0, 26,
                 "You tough am out on painkillers while stress near danger zone."),
            ],
        },
        # Month 7: Career Breakthrough / Visa Compliance Audit
        {
            "title_en": (
                f"Breakthrough {city} Interview Across Town"
                if pathway == "job_hunter"
                else f"Immigration / Compliance Document Renewal"
            ),
            "title_pg": (
                f"Big {city} Job Interview Opportunity Show"
                if pathway == "job_hunter"
                else f"Immigration Renewal & Biometrics Fee Drop"
            ),
            "category": "Work & Hustle" if pathway == "job_hunter" else "Visa & Bureaucracy",
            "severity": "high",
            "brain_en": f"Factoring {country} Visa Compliance • Month {month} Career Pivot • Cash vs Upside",
            "brain_pg": f"{country} Visa / Job Turning Point • Month {month} Cash vs Reward",
            "nar_en": (
                f"You finally land a final-stage interview in {city}! Acing it requires crisp interview attire, "
                f"credential attestation ({fmt(amt(0.25))}), and pausing survival shifts for prep."
                if pathway == "job_hunter"
                else f"An interim permit/insurance renewal notice arrives requiring attested documents and {fmt(amt(0.27))} in processing fees."
            ),
            "nar_pg": (
                f"Final-stage job interview finally click for {city}! To lock am down, you need credential verification, "
                f"clean corporate outfit ({fmt(amt(0.25))}), and time to prep."
                if pathway == "job_hunter"
                else f"Notice enter say you must renew local permit/insurance paper with {fmt(amt(0.27))} official fee."
            ),
            "choices": (
                [
                    ("A", "Go All-In on Prep & Attestation", f"Land role (+{fmt(amt(0.75))}/mo permanent income!)", -amt(0.25), amt(0.75), 10,
                     f"Nailed the interview! Unlocked +{fmt(amt(0.75))}/mo steady income."),
                    ("B", "Budget Prep While Keeping Shifts", f"Land junior contract (+{fmt(amt(0.42))}/mo)", -amt(0.08), amt(0.42), 18,
                     f"Secured a contract role adding +{fmt(amt(0.42))}/mo."),
                    ("C", "Wing It Without Spending Cash", "Save money, miss full-time offer", 0.0, amt(0.12), 15,
                     "Saved cash upfront, only picked up minor freelance hours."),
                ]
                if pathway == "job_hunter"
                else [
                    ("A", "File Priority Verified Submission", "Zero visa anxiety", -amt(0.27), 0.0, -4,
                     "Permit compliance cleared smoothly with priority processing."),
                    ("B", "DIY Standard Filing", "Standard fee, nerve-wracking wait", -amt(0.16), 0.0, 13,
                     "Filed paperwork yourself and anxiously refreshed tracking daily."),
                    ("C", "Request Extension & Pay Late Fee", "Defer some cost, high stress", -amt(0.20), 0.0, 21,
                     "Scrambled before deadline with late administrative surcharges."),
                ]
            ),
            "choices_pg": (
                [
                    ("A", "Prepare Proper With Attestation & Suit", f"Win role (+{fmt(amt(0.75))}/mo permanent salary!)", -amt(0.25), amt(0.75), 10,
                     f"You smash the interview! Steady income jump +{fmt(amt(0.75))}/mo."),
                    ("B", "Do Light Prep While Keeping Shifts", f"Win junior contract (+{fmt(amt(0.42))}/mo)", -amt(0.08), amt(0.42), 18,
                     f"You land contract role wey add +{fmt(amt(0.42))}/mo."),
                    ("C", "Enter Interview Without Spending Cash", "Save upfront cash, miss full-time offer", 0.0, amt(0.12), 15,
                     "You keep cash upfront, collect only small freelance hours."),
                ]
                if pathway == "job_hunter"
                else [
                    ("A", "Pay Priority Verified Filing", "Clear visa mind sharply", -amt(0.27), 0.0, -4,
                     "Permit compliance settle clean with priority tracking."),
                    ("B", "Do Standard DIY Filing", "Lower fee, anxious daily waiting", -amt(0.16), 0.0, 13,
                     "You file paper yourself and refresh portal every morning."),
                    ("C", "Ask Extension & Pay Late Surcharge", "Push part of bill, heavy stress", -amt(0.20), 0.0, 21,
                     "You rush deadline with painful extra admin penalty."),
                ]
            ),
        },
        # Month 8: Transit Breakdown / Fine
        {
            "title_en": f"{city} Transit Strike & Fare Zone Penalty",
            "title_pg": f"{city} Transport Strike & Ticket Fine",
            "category": "Social & Survival",
            "severity": "moderate",
            "brain_en": f"Factoring {city} Commute Disruption • Fine Enforcement • Attendance Risk",
            "brain_pg": f"{city} Transport Wahala • Ticket Penalty • Work Attendance",
            "nar_en": (
                f"A transit disruption in {city} forces expensive rideshares all week, and an inspector slaps you "
                f"with an accidental zone-boundary penalty of {fmt(amt(0.18))}."
            ),
            "nar_pg": (
                f"Transport strike scatter {city} movement this week, Uber chop money, plus ticket inspector "
                f"slap you {fmt(amt(0.18))} zone fine join."
            ),
            "choices": [
                ("A", "Pay Early-Settlement Fine + Rideshares", "Never miss a shift/lecture", -amt(0.24), 0.0, 5,
                 "Paid discounted fine and arrived on time all week."),
                ("B", "Appeal Fine & Walk/Cycle 90 Mins", "Save cash, physical exhaustion", -amt(0.07), 0.0, 16,
                 "Trekked and cycled in rough weather while appealing the fine."),
                ("C", "Buy Second-Hand Bike / Pass Upgrade", "Upfront spend, smoother commute", -amt(0.20), 0.0, -3,
                 "Picked up a used commuter bike and dodged strike chaos."),
            ],
            "choices_pg": [
                ("A", "Pay Early-Settlement Fine & Take Rideshare", "Keep attendance clean all week", -amt(0.24), 0.0, 5,
                 "You settle discounted fine and reach work/class on time."),
                ("B", "Appeal Ticket & Trek/Cycle 90 Mins", "Protect cash, heavy leg stress", -amt(0.07), 0.0, 16,
                 "You trek and cycle inside rough weather while appealing ticket."),
                ("C", "Buy Fairly Used Bicycle / Pass Upgrade", "Pay once now, escape future strike stress", -amt(0.20), 0.0, -3,
                 "You grab solid used bicycle and bypass transport chaos."),
            ],
        },
        # Month 9: Isolation & Diaspora Burnout Crisis
        {
            "title_en": f"Month 9 Homesickness & Isolation Wall",
            "title_pg": f"Month 9 Loneliness & Japa Stress Wall",
            "category": "Social & Survival",
            "severity": "high",
            "brain_en": f"Factoring Diaspora Mental Health • 9-Month Grind Fatigue • Stress Meter Alert",
            "brain_pg": f"Diaspora Mental Strength • 9-Month Hustle Fatigue",
            "nar_en": (
                f"Nine months away from home with non-stop hustle is catching up. Nigerian friends in {city} invite you "
                f"to a weekend gathering & Afro-grill recharge ({fmt(amt(0.19))}), or you can lock yourself indoors."
            ),
            "nar_pg": (
                f"Nine months hustle without breathing space don dey weigh your head down. Naija community for {city} "
                f"invite you come weekend link-up with suya and jollof ({fmt(amt(0.19))})."
            ),
            "choices": [
                ("A", "Join the Naija Link-Up & Recharge", "Big stress relief (-18% stress)", -amt(0.19), 0.0, -18,
                 "Good food, laughter, and community melted 18% off your stress!"),
                ("B", "Host Potluck Jollof at Home", "Budget recharge (-9% stress)", -amt(0.08), 0.0, -9,
                 "Cooked potluck jollof with two friends and recharged modestly."),
                ("C", "Isolate & Pick Up Extra Gig Hours", "Earn cash, dangerous stress spike", amt(0.16), 0.0, 21,
                 "Earned extra cash alone, pushing mental fatigue dangerously high."),
            ],
            "choices_pg": [
                ("A", "Show Face at Naija Link-Up & Unwind", "Heavy stress drop (-18% stress)", -amt(0.19), 0.0, -18,
                 "Proper food, laughter, and community clear 18% stress from your head!"),
                ("B", "Cook Small Potluck Jollof With Friends", "Budget recharge (-9% stress)", -amt(0.08), 0.0, -9,
                 "You share home potluck jollof with two paddies and relax small."),
                ("C", "Lock Indoors Grind Extra Gig Hours", "Collect cash, dangerous stress jump", amt(0.16), 0.0, 21,
                 "You make extra cash solo while mental fatigue climb redline."),
            ],
        },
        # Month 10: Laptop / Phone Breakdown
        {
            "title_en": "Phone & Work Laptop Hardware Failure",
            "title_pg": "Your Laptop Screen & Phone Battery Quench",
            "category": "Work & Hustle",
            "severity": "high",
            "brain_en": f"Factoring Digital Livelihood Dependency • {city} Repair Costs • Month {month}",
            "brain_pg": f"Work Tools Matter • {city} Repair Cost • Month {month}",
            "nar_en": (
                f"Your main laptop refuses to boot right before critical deadlines in {city}. "
                f"Authorized repair/refurb replacement costs {fmt(amt(0.33))}."
            ),
            "nar_pg": (
                f"Your laptop just blank face right when deadline choke for {city}. "
                f"Clean refurb replacement or sharp repair na {fmt(amt(0.33))}."
            ),
            "choices": [
                ("A", "Buy Certified Refurbished Immediately", "Zero downtime, crisp productivity", -amt(0.33), 0.0, 2,
                 "Back online within 3 hours on a solid refurbished machine."),
                ("B", "Backstreet Repair Shop Patch", "Half the cost, anxious reliability", -amt(0.15), 0.0, 14,
                 "Patched motherboard at a small shop; works, with occasional flickers."),
                ("C", "Use Public Library PCs at Night", "Nearly free, exhausting commute", -amt(0.03), 0.0, 23,
                 "Worked late evenings on public computers to protect your last cash."),
            ],
            "choices_pg": [
                ("A", "Buy Certified Refurb Laptop Sharp-Sharp", "Zero work stoppage, full speed", -amt(0.33), 0.0, 2,
                 "You back online inside 3 hours with reliable refurb machine."),
                ("B", "Do Quick Small-Shop Motherboard Patch", "Half price, mind no fully settle", -amt(0.15), 0.0, 14,
                 "Technician patch am; e dey work even though screen flicker small."),
                ("C", "Run Night Shifts on Public Library PCs", "Almost free, heavy evening stress", -amt(0.03), 0.0, 23,
                 "You manage library computers till closing to guard last cash."),
            ],
        },
        # Month 11: Rent Renewal / Lease Hike Notice
        {
            "title_en": f"Year-End {city} Rent Hike & Deposit Top-Up",
            "title_pg": f"Landlord Increase {city} Rent Before Year End",
            "category": "Housing & Bills",
            "severity": "critical",
            "brain_en": f"Factoring {city} Rental Inflation • Month 11 Endgame Runway • Final Stretch",
            "brain_pg": f"{city} Rent Increase • Month 11 Final Lap Pressure",
            "nar_en": (
                f"With 60 days left on your initial tenancy, your landlord proposes a steep renewal increase "
                f"plus an immediate {fmt(amt(0.28))} deposit/admin reconciliation."
            ),
            "nar_pg": (
                f"Just two months to complete Year 1, landlord drop notice say rent don go up plus "
                f"immediate {fmt(amt(0.28))} deposit top-up."
            ),
            "choices": [
                ("A", "Pay Top-Up & Lock Stability", "Stay put safely through Month 12", -amt(0.28), 0.0, 4,
                 "Locked housing stability for the final sprint of Year 1."),
                ("B", "Cite Tenancy Cap & Counter-Offer", "Halve the cost, stressful standoff", -amt(0.13), 0.0, 15,
                 "Negotiated firmly using local tenancy rules and cut the fee."),
                ("C", "Crash in Temporary Sublet for Final Month", "Cheap but chaotic packing", -amt(0.09), 0.0, 22,
                 "Packed bags into a short-term sublet to guard your bank balance."),
            ],
            "choices_pg": [
                ("A", "Pay Top-Up & Lock Peace Till Month 12", "Zero packing drama at finishing line", -amt(0.28), 0.0, 4,
                 "You secure housing stability cleanly for Year-1 final sprint."),
                ("B", "Quote Local Tenancy Rule & Negotiate Down", "Cut increase sharply after tense talk", -amt(0.13), 0.0, 15,
                 "You stand firm on local tenancy law and slash the top-up."),
                ("C", "Move Into Short-Term Sublet Final Month", "Cheap cash exit, tough box packing", -amt(0.09), 0.0, 22,
                 "You carry luggage enter temporary room to protect bank balance."),
            ],
        },
        # Month 12: Final Month Tax / Permit Reconciliation
        {
            "title_en": f"Month 12 Final Visa/Tax Audit & Holiday Pressure",
            "title_pg": f"Month 12 Final Tax/Visa Check & December Billing",
            "category": "FX & Black Tax",
            "severity": "high",
            "brain_en": f"Factoring Month 12 Finish Line • {country} Year-1 Audit • Detty December FOMO",
            "brain_pg": f"Month 12 Finish Line • {country} Year-1 Clearance • Holiday Billing",
            "nar_en": (
                f"Final hurdle of Year 1 in {city}! Annual account/permit reconciliation lands alongside "
                f"heavy holiday gift expectations from family back in Nigeria ({fmt(amt(0.30))})."
            ),
            "nar_pg": (
                f"Last lap of Year 1 for {city}! Year-end account/visa check jam heavy holiday billing "
                f"from everybody for Naija ({fmt(amt(0.30))})."
            ),
            "choices": [
                ("A", "Settle Fees & Send Modest Holiday Gift", "Cross Year 1 with pride", -amt(0.26), 0.0, -6,
                 "Cleared Year-1 obligations and sent modest gifts home!"),
                ("B", "Pay Mandatory Local Fees Only", "Strict discipline to cross Month 12", -amt(0.12), 0.0, 10,
                 "Prioritized mandatory local fees to ensure Year-1 survival."),
                ("C", "Pick Up Holiday Overtime Double-Pay", "Earn final bonus, push stress limit", amt(0.25), 0.0, 19,
                 f"Worked holiday double-shifts for +{fmt(amt(0.25))} to finish in the green!"),
            ],
            "choices_pg": [
                ("A", "Clear Local Fees & Send Modest Home Gift", "Cross Month 12 finish line with pride", -amt(0.26), 0.0, -6,
                 "You clear Year-1 papers cleanly and still bless home small!"),
                ("B", "Pay Compulsory Local Bills Only", "Strict discipline to survive Month 12", -amt(0.12), 0.0, 10,
                 "You lock mandatory compliance bills first to finish strong."),
                ("C", "Work Holiday Double-Pay Overtime", "Grab final bonus, push stress near cap", amt(0.25), 0.0, 19,
                 f"You run holiday overtime for +{fmt(amt(0.25))} to close Year 1 positive!"),
            ],
        },
    ]

    # Pick month-indexed template, skipping if title already seen
    idx = (month - 1) % len(templates)
    chosen = templates[idx]
    for offset in range(len(templates)):
        cand = templates[(idx + offset) % len(templates)]
        t_cand = cand["title_pg"] if is_pidgin else cand["title_en"]
        if t_cand not in seen_titles:
            chosen = cand
            break

    title = chosen["title_pg"] if is_pidgin else chosen["title_en"]
    narrative = chosen["nar_pg"] if is_pidgin else chosen["nar_en"]
    brain_ctx = chosen["brain_pg"] if is_pidgin else chosen["brain_en"]
    raw_choices = chosen["choices_pg"] if is_pidgin else chosen["choices"]

    choice_objs = [
        ChoiceOption(
            id=cid,
            label=label,
            description=desc,
            cost_delta=round(float(c_delta), 2),
            recurring_income_delta=round(float(r_delta), 2),
            stress_delta=int(s_delta),
            outcome_note=note,
        )
        for (cid, label, desc, c_delta, r_delta, s_delta, note) in raw_choices
    ]

    return ShockEvent(
        event_id=f"fallback_m{templates.index(chosen) + 1}",
        month=month,
        title=title,
        category=chosen["category"],
        severity=chosen["severity"],
        narrative=narrative,
        agent_brain_context=brain_ctx,
        choices=choice_objs,
    )
