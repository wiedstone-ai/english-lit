export const DEFAULT_GAS_URL = '';
const GAS_URL_STORAGE_KEY = 'english_lit_gas_url_v1';

export function getGasUrl(): string {
  try {
    return localStorage.getItem(GAS_URL_STORAGE_KEY) || DEFAULT_GAS_URL;
  } catch {
    return DEFAULT_GAS_URL;
  }
}

export function setGasUrl(url: string): void {
  try {
    localStorage.setItem(GAS_URL_STORAGE_KEY, url.trim());
  } catch {}
}
