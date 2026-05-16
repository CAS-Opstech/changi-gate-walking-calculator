const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || '';

async function request(path, options = {}) {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    headers: {
      'Content-Type': 'application/json',
      ...options.headers,
    },
    ...options,
  });

  const data = await response.json().catch(() => null);

  if (!response.ok) {
    throw new Error(data?.detail || 'The calculator service returned an error.');
  }

  return data;
}

export function getGates() {
  return request('/api/gates');
}

export function calculateWalkingTime(startGate, endGate) {
  return request('/api/calculate', {
    method: 'POST',
    body: JSON.stringify({
      start_gate: startGate,
      end_gate: endGate,
    }),
  });
}
