const API_BASE_URL = import.meta.env.VITE_API_BASE_URL || "http://localhost:5000";

export type Tokens = {
  access_token: string;
  refresh_token: string;
};

export async function login(email: string, password: string): Promise<Tokens> {
  const resp = await fetch(`${API_BASE_URL}/api/v1/auth/login`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ email, password })
  });
  const data = await resp.json();
  if (!resp.ok) {
    throw new Error(data?.message || "Erro ao autenticar");
  }
  return data.data as Tokens;
}

export async function refreshToken(refreshToken: string): Promise<Tokens> {
  const resp = await fetch(`${API_BASE_URL}/api/v1/auth/refresh`, {
    method: "POST",
    headers: { Authorization: `Bearer ${refreshToken}` }
  });
  const data = await resp.json();
  if (!resp.ok) {
    throw new Error(data?.message || "Erro ao renovar sessão");
  }
  return data.data as Tokens;
}

export type Item = {
  id: number;
  name: string;
  description?: string | null;
  owner_id: number;
};

export async function listItems(accessToken: string): Promise<Item[]> {
  const resp = await fetch(`${API_BASE_URL}/api/v1/items`, {
    headers: { Authorization: `Bearer ${accessToken}` }
  });
  const data = await resp.json();
  if (!resp.ok) {
    throw new Error(data?.message || "Erro ao listar itens");
  }
  return data.data as Item[];
}

export async function createItem(accessToken: string, name: string, description?: string): Promise<Item> {
  const resp = await fetch(`${API_BASE_URL}/api/v1/items`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
      Authorization: `Bearer ${accessToken}`
    },
    body: JSON.stringify({ name, description })
  });
  const data = await resp.json();
  if (!resp.ok) {
    throw new Error(data?.message || "Erro ao criar item");
  }
  return data.data as Item;
}
