/**
 * Stage 7A Centralized ISO 4217 Currency Reference & Locale Formatter.
 * Mirrors `backend/data/currencies.py` field-for-field for consistent consumption
 * across dashboards, charts, ledgers, shock cards, and verdict exports.
 */

export interface CurrencySourceReference {
  authority: string;
  title: string;
  url: string;
  sourceTier: "official" | "secondary";
  verifiedAt: string;
}

export interface CurrencySpec {
  isoCode: "GBP" | "CAD" | "EUR" | "USD" | "AED" | "AUD" | "RWF" | "NGN";
  isoNumeric: string;
  currencyName: string;
  countries: string[];
  destinationIds: string[];
  symbol: string;
  symbolPosition: "prefix" | "suffix";
  symbolSpace: boolean;
  displayConvention: string;
  majorUnit: string;
  minorUnit: string | null;
  minorUnitFactor: number | null;
  decimalPrecision: number;
  thousandsSeparator: string;
  decimalSeparator: string;
  locale: string;
  banknoteDenominations: string[];
  coinDenominations: string[];
  cashHandlingNote: string;
  source: CurrencySourceReference;
}

export const CURRENCY_SPECS: Record<CurrencySpec["isoCode"], CurrencySpec> = {
  GBP: {
    isoCode: "GBP",
    isoNumeric: "826",
    currencyName: "Pound Sterling",
    countries: ["United Kingdom"],
    destinationIds: ["manchester"],
    symbol: "£",
    symbolPosition: "prefix",
    symbolSpace: false,
    displayConvention: "£1,234.56 (prefix symbol, no space; ISO GBP)",
    majorUnit: "pound",
    minorUnit: "penny (plural: pence)",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-GB",
    banknoteDenominations: ["£5", "£10", "£20", "£50"],
    coinDenominations: ["1p", "2p", "5p", "10p", "20p", "50p", "£1", "£2"],
    cashHandlingNote:
      "Polymer banknotes; full 1p minor-unit coinage remains in circulation, though UK cities are heavily contactless.",
    source: {
      authority: "Bank of England",
      title: "Current Banknotes & Currency Standards",
      url: "https://www.bankofengland.co.uk/banknotes",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  CAD: {
    isoCode: "CAD",
    isoNumeric: "124",
    currencyName: "Canadian Dollar",
    countries: ["Canada"],
    destinationIds: ["toronto"],
    symbol: "C$",
    symbolPosition: "prefix",
    symbolSpace: false,
    displayConvention:
      "C$1,234.56 (disambiguated prefix C$ internationally; $ domestically in en-CA)",
    majorUnit: "dollar",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-CA",
    banknoteDenominations: ["$5", "$10", "$20", "$50", "$100"],
    coinDenominations: ["5¢", "10¢", "25¢", "$1 (loonie)", "$2 (toonie)"],
    cashHandlingNote:
      "The 1¢ penny was withdrawn from circulation; cash transactions round to the nearest 5¢ while electronic/card payments settle to exact 2-decimal cents.",
    source: {
      authority: "Bank of Canada",
      title: "Bank Notes & Currency Overview",
      url: "https://www.bankofcanada.ca/banknotes/",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  EUR: {
    isoCode: "EUR",
    isoNumeric: "978",
    currencyName: "Euro",
    countries: ["Germany", "Ireland"],
    destinationIds: ["berlin", "dublin"],
    symbol: "€",
    symbolPosition: "prefix",
    symbolSpace: false,
    displayConvention:
      "€1,234.56 in Ireland (en-IE) and 1.234,56 € in Germany (de-DE)",
    majorUnit: "euro",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-IE",
    banknoteDenominations: ["€5", "€10", "€20", "€50", "€100", "€200"],
    coinDenominations: ["1c", "2c", "5c", "10c", "20c", "50c", "€1", "€2"],
    cashHandlingNote:
      "Ireland applies voluntary 5c cash rounding (1c/2c rarely used in retail); Germany uses de-DE formatting (1.234,56 €) and retains wider cash usage alongside Girocard/SEPA.",
    source: {
      authority: "European Central Bank",
      title: "Euro Banknotes and Coins",
      url: "https://www.ecb.europa.eu/euro/html/index.en.html",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  USD: {
    isoCode: "USD",
    isoNumeric: "840",
    currencyName: "United States Dollar",
    countries: ["United States"],
    destinationIds: ["houston"],
    symbol: "$",
    symbolPosition: "prefix",
    symbolSpace: false,
    displayConvention:
      "$1,234.56 (US$ or USD when disambiguated internationally)",
    majorUnit: "dollar",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-US",
    banknoteDenominations: ["$1", "$2", "$5", "$10", "$20", "$50", "$100"],
    coinDenominations: ["1¢", "5¢", "10¢", "25¢", "50¢", "$1"],
    cashHandlingNote:
      "Displayed shelf prices exclude state/local sales tax (8.25% in Houston, Texas) and customary service tips, which are added at checkout.",
    source: {
      authority: "U.S. Currency Education Program (Federal Reserve)",
      title: "U.S. Currency Denominations",
      url: "https://www.uscurrency.gov/denominations",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  AED: {
    isoCode: "AED",
    isoNumeric: "784",
    currencyName: "UAE Dirham",
    countries: ["United Arab Emirates"],
    destinationIds: ["dubai"],
    symbol: "AED",
    symbolPosition: "prefix",
    symbolSpace: true,
    displayConvention:
      "AED 1,234.50 (ISO prefix with space in English UX; د.إ in Arabic)",
    majorUnit: "dirham",
    minorUnit: "fils",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-AE",
    banknoteDenominations: [
      "AED 5",
      "AED 10",
      "AED 20",
      "AED 50",
      "AED 100",
      "AED 200",
      "AED 500",
      "AED 1,000",
    ],
    coinDenominations: ["25 fils", "50 fils", "1 dirham"],
    cashHandlingNote:
      "Although 1 AED = 100 fils electronically, everyday circulating coins start at 25 fils (0.25 AED); AED is pegged to USD at 3.6725 AED/USD.",
    source: {
      authority: "Central Bank of the UAE",
      title: "Currency & Banknotes of the UAE",
      url: "https://www.centralbank.ae/en/our-operations/currency-and-coins/",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  AUD: {
    isoCode: "AUD",
    isoNumeric: "036",
    currencyName: "Australian Dollar",
    countries: ["Australia"],
    destinationIds: ["sydney"],
    symbol: "A$",
    symbolPosition: "prefix",
    symbolSpace: false,
    displayConvention:
      "A$1,234.56 (disambiguated prefix A$ internationally; $ domestically in en-AU)",
    majorUnit: "dollar",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-AU",
    banknoteDenominations: ["$5", "$10", "$20", "$50", "$100"],
    coinDenominations: ["5c", "10c", "20c", "50c", "$1", "$2"],
    cashHandlingNote:
      "1c and 2c coins were withdrawn; cash totals round to the nearest 5c while card/EFTPOS transactions settle to exact 2-decimal cents. Residential rents in Sydney are quoted weekly.",
    source: {
      authority: "Reserve Bank of Australia",
      title: "Banknotes of Australia",
      url: "https://banknotes.rba.gov.au/",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  RWF: {
    isoCode: "RWF",
    isoNumeric: "646",
    currencyName: "Rwandan Franc",
    countries: ["Rwanda"],
    destinationIds: ["kigali"],
    symbol: "RWF",
    symbolPosition: "prefix",
    symbolSpace: true,
    displayConvention:
      "RWF 125,000 (0 decimal places in ISO 4217 and everyday pricing; FRw locally)",
    majorUnit: "franc",
    minorUnit: "centime (obsolete / non-circulating)",
    minorUnitFactor: null,
    decimalPrecision: 0,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-RW",
    banknoteDenominations: ["500 FRw", "1,000 FRw", "2,000 FRw", "5,000 FRw"],
    coinDenominations: ["1 FRw", "5 FRw", "10 FRw", "20 FRw", "50 FRw", "100 FRw"],
    cashHandlingNote:
      "ISO 4217 minor unit exponent is 0; centimes are not in circulation and all retail, mobile-money (MoMo), and RRA tax amounts are whole Rwandan Francs.",
    source: {
      authority: "National Bank of Rwanda (BNR)",
      title: "Currency & Legal Tender of Rwanda",
      url: "https://www.bnr.rw/currency/",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
  NGN: {
    isoCode: "NGN",
    isoNumeric: "566",
    currencyName: "Nigerian Naira",
    countries: ["Nigeria"],
    destinationIds: [],
    symbol: "₦",
    symbolPosition: "prefix",
    symbolSpace: false,
    displayConvention:
      "₦18,000,000 (departure base currency; kobo used in banking ledgers, whole Naira in everyday pricing)",
    majorUnit: "naira",
    minorUnit: "kobo",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-NG",
    banknoteDenominations: ["₦5", "₦10", "₦20", "₦50", "₦100", "₦200", "₦500", "₦1,000"],
    coinDenominations: ["50 kobo", "₦1", "₦2 (rarely circulated)"],
    cashHandlingNote:
      "JapaSim departure base currency; 1 NGN = 100 kobo in banking systems, while physical retail and relocation budgets are denominated in whole Naira.",
    source: {
      authority: "Central Bank of Nigeria (CBN)",
      title: "Currency Operations & Legal Tender",
      url: "https://www.cbn.gov.ng/Currency/",
      sourceTier: "official",
      verifiedAt: "2026-12-14",
    },
  },
};

const DESTINATION_OVERRIDES: Record<
  string,
  Pick<
    CurrencySpec,
    "thousandsSeparator" | "decimalSeparator" | "symbolPosition" | "symbolSpace"
  >
> = {
  berlin: {
    thousandsSeparator: ".",
    decimalSeparator: ",",
    symbolPosition: "suffix",
    symbolSpace: true,
  },
  dublin: {
    thousandsSeparator: ",",
    decimalSeparator: ".",
    symbolPosition: "prefix",
    symbolSpace: false,
  },
};

/**
 * Deterministic locale-aware formatter respecting ISO 4217 decimal precision
 * (e.g. 0 decimals for RWF) and destination-specific EUR formatting (de-DE vs en-IE).
 */
export function formatLocalizedCurrency(
  amount: number,
  isoCode: CurrencySpec["isoCode"],
  options?: { destinationId?: string; includeDecimals?: boolean }
): string {
  const spec = CURRENCY_SPECS[isoCode];
  const override = options?.destinationId
    ? DESTINATION_OVERRIDES[options.destinationId]
    : undefined;

  const thousandsSep = override?.thousandsSeparator ?? spec.thousandsSeparator;
  const decimalSep = override?.decimalSeparator ?? spec.decimalSeparator;
  const symbolPosition = override?.symbolPosition ?? spec.symbolPosition;
  const symbolSpace = override?.symbolSpace ?? spec.symbolSpace;

  const precision =
    options?.includeDecimals === false ? 0 : spec.decimalPrecision;

  const negative = amount < 0;
  const absVal = Math.abs(amount);

  let formattedNum: string;
  if (precision === 0) {
    formattedNum = Math.round(absVal)
      .toString()
      .replace(/\B(?=(\d{3})+(?!\d))/g, thousandsSep);
  } else {
    const fixed = absVal.toFixed(precision);
    const [intRaw, fracRaw] = fixed.split(".");
    const intPart = intRaw.replace(/\B(?=(\d{3})+(?!\d))/g, thousandsSep);
    formattedNum = `${intPart}${decimalSep}${fracRaw}`;
  }

  const space = symbolSpace ? " " : "";
  const body =
    symbolPosition === "suffix"
      ? `${formattedNum}${space}${spec.symbol}`
      : `${spec.symbol}${space}${formattedNum}`;

  return negative ? `-${body}` : body;
}
