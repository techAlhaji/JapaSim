import {
  CitiesCatalogResponse,
  DestinationProfile,
  LanguageType,
  PathwayType,
  SimulationState,
  TurnResponse,
  VerdictResponse,
} from "./types";

// Defaults to same-origin relative paths (/api/...) so Vercel multi-service
// rewrites and local Next.js dev proxies work seamlessly without hardcoded ports.
const API_BASE = process.env.NEXT_PUBLIC_API_URL?.replace(/\/$/, "") ?? "";

const DEFAULT_TIMEOUT_MS = 25_000;
const CATALOG_TIMEOUT_MS = 10_000;

async function fetchWithTimeout(
  url: string,
  options: RequestInit = {},
  timeoutMs: number = DEFAULT_TIMEOUT_MS
): Promise<Response> {
  const controller = new AbortController();
  const timer = setTimeout(() => controller.abort(), timeoutMs);
  try {
    return await fetch(url, {
      ...options,
      signal: controller.signal,
    });
  } catch (err) {
    if (err instanceof DOMException && err.name === "AbortError") {
      throw new Error(
        `Mission server timed out after ${Math.round(
          timeoutMs / 1000
        )}s. Please retry.`
      );
    }
    throw new Error(
      "Unable to reach the JapaSim backend service. Please check your connection or verify the API server is running."
    );
  } finally {
    clearTimeout(timer);
  }
}

async function handleResponse<T>(res: Response): Promise<T> {
  if (!res.ok) {
    let detail = `Request failed (${res.status})`;
    try {
      const errBody = await res.json();
      if (errBody?.detail) {
        detail =
          typeof errBody.detail === "string"
            ? errBody.detail
            : JSON.stringify(errBody.detail);
      }
    } catch {
      // ignore json parse error
    }
    throw new Error(detail);
  }
  return res.json() as Promise<T>;
}

export async function fetchCitiesCatalog(): Promise<CitiesCatalogResponse> {
  const res = await fetchWithTimeout(
    `${API_BASE}/api/cities`,
    { cache: "no-store" },
    CATALOG_TIMEOUT_MS
  );
  return handleResponse<CitiesCatalogResponse>(res);
}

export async function resolveCustomDestination(
  destination: string
): Promise<DestinationProfile> {
  const res = await fetchWithTimeout(`${API_BASE}/api/cities/resolve`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ destination }),
  });
  return handleResponse<DestinationProfile>(res);
}

export async function startSimulation(payload: {
  destination: string;
  starting_naira: number;
  pathway: PathwayType;
  language: LanguageType;
  resolved_profile?: DestinationProfile | null;
}): Promise<TurnResponse> {
  const res = await fetchWithTimeout(`${API_BASE}/api/simulate/start`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handleResponse<TurnResponse>(res);
}

export async function stepSimulation(payload: {
  state: SimulationState;
  choice_id: "A" | "B" | "C";
}): Promise<TurnResponse> {
  const res = await fetchWithTimeout(`${API_BASE}/api/simulate/step`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
  return handleResponse<TurnResponse>(res);
}

export async function fetchVerdict(
  state: SimulationState
): Promise<VerdictResponse> {
  const res = await fetchWithTimeout(`${API_BASE}/api/simulate/verdict`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ state }),
  });
  return handleResponse<VerdictResponse>(res);
}

export function formatCurrency(
  amount: number,
  symbol: string,
  compact = false
): string {
  const sign = amount < 0 ? "-" : "";
  const abs = Math.abs(amount);
  if (compact && abs >= 1_000_000) {
    return `${sign}${symbol}${(abs / 1_000_000).toFixed(2)}M`;
  }
  if (compact && abs >= 10_000) {
    return `${sign}${symbol}${(abs / 1_000).toFixed(1)}k`;
  }
  return `${sign}${symbol}${Math.round(abs).toLocaleString("en-US")}`;
}

export function formatNaira(amount: number, compact = true): string {
  const sign = amount < 0 ? "-" : "";
  const abs = Math.abs(amount);
  if (compact && abs >= 1_000_000) {
    return `${sign}₦${(abs / 1_000_000).toFixed(2)}M`;
  }
  return `${sign}₦${Math.round(abs).toLocaleString("en-US")}`;
}
