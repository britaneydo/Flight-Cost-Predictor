(function (window) {
  const DEFAULT_BASE = 'http://127.0.0.1:5000';
  const BASE_URL = window.API_BASE_URL || DEFAULT_BASE;

  // Send a request to the backend and return parsed JSON
  async function fetchJson(path, opts) {
    const res = await fetch(BASE_URL + path, opts);
    if (!res.ok) {
      const text = await res.text();
      throw new Error(`HTTP ${res.status}: ${text}`);
    }
    return res.json();
  }

  // Request flight options for a destination airport and departure date
  async function getFlights(destination, date) {
    const params = new URLSearchParams({
      to: destination,
      depart: date
    });  
    return fetchJson(`/flight-options?${params}`);
  }
  window.api = { getFlights };

})(window);

