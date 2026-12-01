const API_BASE_URL = "https://yusrida04-unimed-menfess-api.hf.space";

export function anonToken() {
  let t = localStorage.getItem("anon_token");
  if (!t) {
    t = crypto.randomUUID();
    localStorage.setItem("anon_token", t);
  }
  return t;
}

export async function apiFetch(endpoint, options = {}) {
  const headers = {
      "Content-Type": "application/json",
      "X-Anon-Token": anonToken(),
      ...options.headers,
  };

  const res = await fetch(`${API_BASE_URL}${endpoint}`, {
    ...options,
    headers,
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({}));
    throw new Error(err.detail || "Terjadi kesalahan");
  }
  return res.json();
}
