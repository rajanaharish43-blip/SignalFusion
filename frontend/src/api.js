const API_BASE = '/api';
const AUTH_TOKEN_KEY = 'signalfusion_api_token';

export function getAuthToken() {
    return sessionStorage.getItem(AUTH_TOKEN_KEY);
}

export function setAuthToken(token) {
    sessionStorage.setItem(AUTH_TOKEN_KEY, token);
}

export function clearAuthToken() {
    sessionStorage.removeItem(AUTH_TOKEN_KEY);
}

async function request(path, options = {}) {
    const token = getAuthToken();
    const headers = new Headers(options.headers);
    if (token) {
        headers.set('Authorization', `Bearer ${token}`);
    }

    const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
    if (res.status === 401) {
        clearAuthToken();
        window.dispatchEvent(new Event('signalfusion:unauthorized'));
    }
    if (!res.ok) {
        throw new Error(`Request failed (${res.status}): ${await res.text()}`);
    }
    return res.json();
}

export function simulateAttack(scenario) {
    return request(`/simulate/${encodeURIComponent(scenario)}`, { method: 'POST' });
}

export function fetchStats() {
    return request('/dashboard/stats');
}

export function fetchIncidents() {
    return request('/incidents');
}

export function fetchIncident(id) {
    return request(`/incidents/${encodeURIComponent(id)}`);
}

export function fetchAlerts() {
    return request('/alerts');
}
