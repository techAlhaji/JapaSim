from __future__ import annotations

from typing import Dict, List

from data.realism_schemas import CurrencySpec, SourceReference

VERIFIED_DATE = "2026-12-14"

CURRENCY_SPECS: List[CurrencySpec] = [
    CurrencySpec(
        iso_code="GBP",
        iso_numeric="826",
        currency_name="Pound Sterling",
        countries=["United Kingdom"],
        destination_ids=["manchester"],
        symbol="£",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="£1,234.56 (prefix symbol, no space; ISO GBP)",
        major_unit="pound",
        minor_unit="penny (plural: pence)",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-GB",
        banknote_denominations=["£5", "£10", "£20", "£50"],
        coin_denominations=["1p", "2p", "5p", "10p", "20p", "50p", "£1", "£2"],
        cash_handling_note="Polymer banknotes; full 1p minor-unit coinage remains in circulation, though UK cities are heavily contactless.",
        source=SourceReference(
            authority="Bank of England",
            title="Current Banknotes & Currency Standards",
            url="https://www.bankofengland.co.uk/banknotes",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="CAD",
        iso_numeric="124",
        currency_name="Canadian Dollar",
        countries=["Canada"],
        destination_ids=["toronto"],
        symbol="C$",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="C$1,234.56 (disambiguated prefix C$ internationally; $ domestically in en-CA)",
        major_unit="dollar",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-CA",
        banknote_denominations=["$5", "$10", "$20", "$50", "$100"],
        coin_denominations=["5¢", "10¢", "25¢", "$1 (loonie)", "$2 (toonie)"],
        cash_handling_note="The 1¢ penny was withdrawn from circulation; cash transactions round to the nearest 5¢ while electronic/card payments settle to exact 2-decimal cents.",
        source=SourceReference(
            authority="Bank of Canada",
            title="Bank Notes & Currency Overview",
            url="https://www.bankofcanada.ca/banknotes/",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="EUR",
        iso_numeric="978",
        currency_name="Euro",
        countries=["Germany", "Ireland", "Netherlands", "France", "Finland"],
        destination_ids=["berlin", "dublin", "amsterdam", "paris", "helsinki"],
        symbol="€",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="€1,234.56 in Ireland (en-IE) and 1.234,56 € in Germany (de-DE)",
        major_unit="euro",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-IE",
        banknote_denominations=["€5", "€10", "€20", "€50", "€100", "€200"],
        coin_denominations=["1c", "2c", "5c", "10c", "20c", "50c", "€1", "€2"],
        cash_handling_note="Ireland applies voluntary 5c cash rounding (1c/2c rarely used in retail); Germany uses de-DE formatting (1.234,56 €) and retains wider cash usage alongside Girocard/SEPA.",
        source=SourceReference(
            authority="European Central Bank",
            title="Euro Banknotes and Coins",
            url="https://www.ecb.europa.eu/euro/html/index.en.html",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="USD",
        iso_numeric="840",
        currency_name="United States Dollar",
        countries=["United States"],
        destination_ids=["houston"],
        symbol="$",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="$1,234.56 (US$ or USD when disambiguated internationally)",
        major_unit="dollar",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-US",
        banknote_denominations=["$1", "$2", "$5", "$10", "$20", "$50", "$100"],
        coin_denominations=["1¢", "5¢", "10¢", "25¢", "50¢", "$1"],
        cash_handling_note="Displayed shelf prices exclude state/local sales tax (8.25% in Houston, Texas) and customary service tips, which are added at checkout.",
        source=SourceReference(
            authority="U.S. Currency Education Program (Federal Reserve)",
            title="U.S. Currency Denominations",
            url="https://www.uscurrency.gov/denominations",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="AED",
        iso_numeric="784",
        currency_name="UAE Dirham",
        countries=["United Arab Emirates"],
        destination_ids=["dubai"],
        symbol="AED",
        symbol_position="prefix",
        symbol_space=True,
        display_convention="AED 1,234.50 (ISO prefix with space in English UX; د.إ in Arabic)",
        major_unit="dirham",
        minor_unit="fils",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-AE",
        banknote_denominations=["AED 5", "AED 10", "AED 20", "AED 50", "AED 100", "AED 200", "AED 500", "AED 1,000"],
        coin_denominations=["25 fils", "50 fils", "1 dirham"],
        cash_handling_note="Although 1 AED = 100 fils electronically, everyday circulating coins start at 25 fils (0.25 AED); AED is pegged to USD at 3.6725 AED/USD.",
        source=SourceReference(
            authority="Central Bank of the UAE",
            title="Currency & Banknotes of the UAE",
            url="https://www.centralbank.ae/en/our-operations/currency-and-coins/",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="AUD",
        iso_numeric="036",
        currency_name="Australian Dollar",
        countries=["Australia"],
        destination_ids=["sydney"],
        symbol="A$",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="A$1,234.56 (disambiguated prefix A$ internationally; $ domestically in en-AU)",
        major_unit="dollar",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-AU",
        banknote_denominations=["$5", "$10", "$20", "$50", "$100"],
        coin_denominations=["5c", "10c", "20c", "50c", "$1", "$2"],
        cash_handling_note="1c and 2c coins were withdrawn; cash totals round to the nearest 5c while card/EFTPOS transactions settle to exact 2-decimal cents. Residential rents in Sydney are quoted weekly.",
        source=SourceReference(
            authority="Reserve Bank of Australia",
            title="Banknotes of Australia",
            url="https://banknotes.rba.gov.au/",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="RWF",
        iso_numeric="646",
        currency_name="Rwandan Franc",
        countries=["Rwanda"],
        destination_ids=["kigali"],
        symbol="RWF",
        symbol_position="prefix",
        symbol_space=True,
        display_convention="RWF 125,000 (0 decimal places in ISO 4217 and everyday pricing; FRw locally)",
        major_unit="franc",
        minor_unit="centime (obsolete / non-circulating)",
        minor_unit_factor=None,
        decimal_precision=0,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-RW",
        banknote_denominations=["500 FRw", "1,000 FRw", "2,000 FRw", "5,000 FRw"],
        coin_denominations=["1 FRw", "5 FRw", "10 FRw", "20 FRw", "50 FRw", "100 FRw"],
        cash_handling_note="ISO 4217 minor unit exponent is 0; centimes are not in circulation and all retail, mobile-money (MoMo), and RRA tax amounts are whole Rwandan Francs.",
        source=SourceReference(
            authority="National Bank of Rwanda (BNR)",
            title="Currency & Legal Tender of Rwanda",
            url="https://www.bnr.rw/currency/",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="NGN",
        iso_numeric="566",
        currency_name="Nigerian Naira",
        countries=["Nigeria"],
        destination_ids=[],
        symbol="₦",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="₦18,000,000 (departure base currency; kobo used in banking ledgers, whole Naira in everyday pricing)",
        major_unit="naira",
        minor_unit="kobo",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-NG",
        banknote_denominations=["₦5", "₦10", "₦20", "₦50", "₦100", "₦200", "₦500", "₦1,000"],
        coin_denominations=["50 kobo", "₦1", "₦2 (rarely circulated)"],
        cash_handling_note="JapaSim departure base currency; 1 NGN = 100 kobo in banking systems, while physical retail and relocation budgets are denominated in whole Naira.",
        source=SourceReference(
            authority="Central Bank of Nigeria (CBN)",
            title="Currency Operations & Legal Tender",
            url="https://www.cbn.gov.ng/Currency/",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="QAR",
        iso_numeric="634",
        currency_name="Qatari Riyal",
        countries=["Qatar"],
        destination_ids=["doha"],
        symbol="QR",
        symbol_position="prefix",
        symbol_space=True,
        display_convention="QR 1,234.56 (pegged to USD at 3.64 QAR = 1 USD)",
        major_unit="riyal",
        minor_unit="dirham",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-QA",
        banknote_denominations=["1 QR", "5 QR", "10 QR", "50 QR", "100 QR", "200 QR", "500 QR"],
        coin_denominations=["1 dirham", "5 dirhams", "10 dirhams", "25 dirhams", "50 dirhams"],
        cash_handling_note="Officially pegged to the US Dollar at 3.64 QAR per USD; cards and mobile wallets are widely accepted across Doha.",
        source=SourceReference(
            authority="Qatar Central Bank (QCB)",
            title="Currency & Exchange Rate Policy",
            url="https://www.qcb.gov.qa/en/Pages/Currency.aspx",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="ZAR",
        iso_numeric="710",
        currency_name="South African Rand",
        countries=["South Africa"],
        destination_ids=["johannesburg"],
        symbol="R",
        symbol_position="prefix",
        symbol_space=True,
        display_convention="R 1,234.56 (prefix R symbol; ISO ZAR)",
        major_unit="rand",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-ZA",
        banknote_denominations=["R10", "R20", "R50", "R100", "R200"],
        coin_denominations=["10c", "20c", "50c", "R1", "R2", "R5"],
        cash_handling_note="1c, 2c, and 5c coins are no longer minted; retail cash totals round to the nearest 10c while EFT and card payments settle to exact cents.",
        source=SourceReference(
            authority="South African Reserve Bank (SARB)",
            title="South African Banknotes and Coin",
            url="https://www.resbank.co.za/en/home/what-we-do/banknotes-and-coin",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="KES",
        iso_numeric="404",
        currency_name="Kenyan Shilling",
        countries=["Kenya"],
        destination_ids=["nairobi"],
        symbol="KSh",
        symbol_position="prefix",
        symbol_space=True,
        display_convention="KSh 12,500 (prefix KSh; ISO KES, heavily transacted via M-Pesa)",
        major_unit="shilling",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=0,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-KE",
        banknote_denominations=["KSh 50", "KSh 100", "KSh 200", "KSh 500", "KSh 1,000"],
        coin_denominations=["KSh 1", "KSh 5", "KSh 10", "KSh 20"],
        cash_handling_note="Everyday retail, rent, utility bills, and matatu/ride fares in Nairobi are quoted in whole Kenyan Shillings and widely settled via M-Pesa.",
        source=SourceReference(
            authority="Central Bank of Kenya (CBK)",
            title="Currency & Legal Tender",
            url="https://www.centralbank.go.ke/currency/",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="SGD",
        iso_numeric="702",
        currency_name="Singapore Dollar",
        countries=["Singapore"],
        destination_ids=["singapore"],
        symbol="S$",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="S$1,234.56 (disambiguated prefix S$ internationally; $ domestically)",
        major_unit="dollar",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-SG",
        banknote_denominations=["S$2", "S$5", "S$10", "S$50", "S$100", "S$1,000"],
        coin_denominations=["5¢", "10¢", "20¢", "50¢", "S$1"],
        cash_handling_note="PayNow QR, NETS, and contactless cards dominate daily spending; 1¢ coins are no longer issued and cash totals round to 5¢.",
        source=SourceReference(
            authority="Monetary Authority of Singapore (MAS)",
            title="Currency Overview",
            url="https://www.mas.gov.sg/currency",
            verified_at=VERIFIED_DATE,
        ),
    ),
    CurrencySpec(
        iso_code="NZD",
        iso_numeric="554",
        currency_name="New Zealand Dollar",
        countries=["New Zealand"],
        destination_ids=["auckland"],
        symbol="NZ$",
        symbol_position="prefix",
        symbol_space=False,
        display_convention="NZ$1,234.56 (disambiguated prefix NZ$ internationally; $ domestically)",
        major_unit="dollar",
        minor_unit="cent",
        minor_unit_factor=100,
        decimal_precision=2,
        thousands_separator=",",
        decimal_separator=".",
        locale="en-NZ",
        banknote_denominations=["$5", "$10", "$20", "$50", "$100"],
        coin_denominations=["10¢", "20¢", "50¢", "$1", "$2"],
        cash_handling_note="EFTPOS and contactless cards are standard across Auckland; 1¢, 2¢, and 5¢ coins are demonetised and cash totals use Swedish rounding to 10¢.",
        source=SourceReference(
            authority="Reserve Bank of New Zealand (RBNZ)",
            title="Banknotes and Coins",
            url="https://www.rbnz.govt.nz/money-and-cash/banknotes-and-coins",
            verified_at=VERIFIED_DATE,
        ),
    ),
]

CURRENCY_BY_CODE: Dict[str, CurrencySpec] = {spec.iso_code: spec for spec in CURRENCY_SPECS}

DESTINATION_CURRENCY_LOCALE_OVERRIDES: Dict[str, Dict[str, str]] = {
    "berlin": {
        "iso_code": "EUR",
        "locale": "de-DE",
        "thousands_separator": ".",
        "decimal_separator": ",",
        "symbol_position": "suffix",
        "symbol_space": "true",
    },
    "dublin": {
        "iso_code": "EUR",
        "locale": "en-IE",
        "thousands_separator": ",",
        "decimal_separator": ".",
        "symbol_position": "prefix",
        "symbol_space": "false",
    },
    "amsterdam": {
        "iso_code": "EUR",
        "locale": "nl-NL",
        "thousands_separator": ".",
        "decimal_separator": ",",
        "symbol_position": "prefix",
        "symbol_space": "true",
    },
    "paris": {
        "iso_code": "EUR",
        "locale": "fr-FR",
        "thousands_separator": " ",
        "decimal_separator": ",",
        "symbol_position": "suffix",
        "symbol_space": "true",
    },
    "helsinki": {
        "iso_code": "EUR",
        "locale": "fi-FI",
        "thousands_separator": " ",
        "decimal_separator": ",",
        "symbol_position": "suffix",
        "symbol_space": "true",
    },
}


def get_currency_precision(iso_code: str) -> int:
    """Return ISO 4217 decimal precision for a currency code (e.g. 0 for RWF, 2 for GBP/USD/EUR)."""
    spec = CURRENCY_BY_CODE.get(iso_code.upper())
    return spec.decimal_precision if spec is not None else 2


def round_currency_amount(amount: float, iso_code: str) -> float:
    """
    Deterministic currency-precision rounding rule.
    Preserves 0-decimal integrity for RWF while keeping 2-decimal precision for GBP/CAD/EUR/USD/AED/AUD/NGN.
    """
    precision = get_currency_precision(iso_code)
    if precision == 0:
        return float(round(amount))
    return round(float(amount), precision)


def format_currency_amount(
    amount: float,
    iso_code: str,
    *,
    destination_id: str | None = None,
    include_decimals: bool | None = None,
) -> str:
    """
    Deterministic, locale-aware currency formatter backed by CURRENCY_BY_CODE.
    Respects 0-decimal currencies (e.g. RWF) and destination-specific EUR conventions
    (de-DE for Berlin vs. en-IE for Dublin).
    """
    spec = CURRENCY_BY_CODE[iso_code.upper()]
    override = DESTINATION_CURRENCY_LOCALE_OVERRIDES.get(destination_id or "")

    thousands_sep = override["thousands_separator"] if override else spec.thousands_separator
    decimal_sep = override["decimal_separator"] if override else spec.decimal_separator
    symbol_position = override["symbol_position"] if override else spec.symbol_position
    symbol_space = (override["symbol_space"] == "true") if override else spec.symbol_space

    precision = spec.decimal_precision
    if include_decimals is False:
        precision = 0

    negative = amount < 0
    abs_val = abs(amount)

    if precision == 0:
        int_part = f"{round(abs_val):,}".replace(",", thousands_sep)
        formatted_num = int_part
    else:
        raw = f"{abs_val:,.{precision}f}"
        int_raw, frac_raw = raw.split(".")
        int_part = int_raw.replace(",", thousands_sep)
        formatted_num = f"{int_part}{decimal_sep}{frac_raw}"

    space = " " if symbol_space else ""
    if symbol_position == "suffix":
        body = f"{formatted_num}{space}{spec.symbol}"
    else:
        body = f"{spec.symbol}{space}{formatted_num}"

    return f"-{body}" if negative else body
