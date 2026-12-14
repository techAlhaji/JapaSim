/**
 * Stage 7A Centralized ISO 4217 Currency Reference & Locale Formatter.
 * Mirrors `backend/data/currencies.py` for consistent future consumption across
 * dashboards, charts, ledgers, shock cards, and verdict exports.
 */

export interface CurrencySpec {
  isoCode: "GBP" | "CAD" | "EUR" | "USD" | "AED" | "AUD" | "RWF" | "NGN";
  isoNumeric: string;
  currencyName: string;
  countries: string[];
  destinationIds: string[];
  symbol: string;
  symbolPosition: "prefix" | "suffix";
  symbolSpace: boolean;
  majorUnit: string;
  minorUnit: string | null;
  minorUnitFactor: number | null;
  decimalPrecision: number;
  thousandsSeparator: string;
  decimalSeparator: string;
  locale: string;
  cashHandlingNote: string;
  verifiedAt: string;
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
    majorUnit: "pound",
    minorUnit: "penny (plural: pence)",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-GB",
    cashHandlingNote: "Polymer banknotes; 1p minor-unit coins remain in circulation.",
    verifiedAt: "2026-12-14",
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
    majorUnit: "dollar",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-CA",
    cashHandlingNote: "1¢ penny withdrawn; cash rounds to 5¢, electronic settles to 2 decimals.",
    verifiedAt: "2026-12-14",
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
    majorUnit: "euro",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-IE",
    cashHandlingNote: "en-IE uses €1,234.56 (Dublin); de-DE uses 1.234,56 € (Berlin).",
    verifiedAt: "2026-12-14",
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
    majorUnit: "dollar",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-US",
    cashHandlingNote: "Shelf prices exclude 8.25% Houston sales tax and customary service tips.",
    verifiedAt: "2026-12-14",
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
    majorUnit: "dirham",
    minorUnit: "fils",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-AE",
    cashHandlingNote: "1 AED = 100 fils electronically; circulating coins start at 25 fils.",
    verifiedAt: "2026-12-14",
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
    majorUnit: "dollar",
    minorUnit: "cent",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-AU",
    cashHandlingNote: "1c/2c coins withdrawn; cash rounds to 5c; Sydney rents are quoted weekly.",
    verifiedAt: "2026-12-14",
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
    majorUnit: "franc",
    minorUnit: "centime (obsolete / non-circulating)",
    minorUnitFactor: null,
    decimalPrecision: 0,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-RW",
    cashHandlingNote: "ISO 4217 exponent is 0; whole Rwandan Francs only in cash, MoMo, and RRA tax.",
    verifiedAt: "2026-12-14",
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
    majorUnit: "naira",
    minorUnit: "kobo",
    minorUnitFactor: 100,
    decimalPrecision: 2,
    thousandsSeparator: ",",
    decimalSeparator: ".",
    locale: "en-NG",
    cashHandlingNote: "JapaSim departure base currency; whole Naira in everyday relocation budgets.",
    verifiedAt: "2026-12-14",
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
