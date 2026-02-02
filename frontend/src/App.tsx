import { useEffect, useMemo, useState } from "react";
import { createItem, listItems, login, refreshToken, type Item, type Tokens } from "./api";

const STORAGE_KEY = "crud_basic_tokens";

export default function App() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [tokens, setTokens] = useState<Tokens | null>(() => {
    const raw = localStorage.getItem(STORAGE_KEY);
    return raw ? (JSON.parse(raw) as Tokens) : null;
  });
  const [items, setItems] = useState<Item[]>([]);
  const [itemName, setItemName] = useState("");
  const [itemDesc, setItemDesc] = useState("");

  const isAuthenticated = useMemo(() => Boolean(tokens?.access_token), [tokens]);

  useEffect(() => {
    if (!isAuthenticated) return;
    setLoading(true);
    listItems(tokens!.access_token)
      .then(setItems)
      .catch(async (err) => {
        if (err.message.includes("token")) {
          try {
            const newTokens = await refreshToken(tokens!.refresh_token);
            setTokens(newTokens);
            localStorage.setItem(STORAGE_KEY, JSON.stringify(newTokens));
            const data = await listItems(newTokens.access_token);
            setItems(data);
            return;
          } catch (refreshErr: any) {
            setError(refreshErr.message);
          }
        }
        setError(err.message);
      })
      .finally(() => setLoading(false));
  }, [isAuthenticated, tokens]);

  async function handleLogin(e: React.FormEvent) {
    e.preventDefault();
    setError(null);
    setLoading(true);
    try {
      const newTokens = await login(email, password);
      setTokens(newTokens);
      localStorage.setItem(STORAGE_KEY, JSON.stringify(newTokens));
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  async function handleCreateItem(e: React.FormEvent) {
    e.preventDefault();
    if (!tokens) return;
    setError(null);
    setLoading(true);
    try {
      const item = await createItem(tokens.access_token, itemName, itemDesc || undefined);
      setItems((prev) => [item, ...prev]);
      setItemName("");
      setItemDesc("");
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  }

  function handleLogout() {
    setTokens(null);
    localStorage.removeItem(STORAGE_KEY);
    setItems([]);
  }

  return (
    <div className="page">
      <header className="header">
        <h1>Gestão Interna</h1>
        {isAuthenticated ? (
          <button className="btn ghost" onClick={handleLogout}>Sair</button>
        ) : null}
      </header>

      <main className="content">
        {error ? <div className="alert error">{error}</div> : null}

        {!isAuthenticated ? (
          <section className="card">
            <h2>Acesso</h2>
            <form onSubmit={handleLogin} className="form">
              <label>
                Email
                <input type="email" required value={email} onChange={(e) => setEmail(e.target.value)} />
              </label>
              <label>
                Senha
                <input type="password" required value={password} onChange={(e) => setPassword(e.target.value)} />
              </label>
              <button className="btn" type="submit" disabled={loading}>
                {loading ? "Entrando..." : "Entrar"}
              </button>
            </form>
          </section>
        ) : (
          <section className="grid">
            <div className="card">
              <h2>Novo Item</h2>
              <form onSubmit={handleCreateItem} className="form">
                <label>
                  Nome
                  <input value={itemName} onChange={(e) => setItemName(e.target.value)} required minLength={2} />
                </label>
                <label>
                  Descrição
                  <textarea value={itemDesc} onChange={(e) => setItemDesc(e.target.value)} rows={4} />
                </label>
                <button className="btn" type="submit" disabled={loading}>
                  {loading ? "Salvando..." : "Criar"}
                </button>
              </form>
            </div>
            <div className="card">
              <h2>Itens</h2>
              {loading && items.length === 0 ? (
                <p>Carregando...</p>
              ) : items.length === 0 ? (
                <p>Nenhum item encontrado.</p>
              ) : (
                <ul className="list">
                  {items.map((item) => (
                    <li key={item.id}>
                      <div className="list-title">{item.name}</div>
                      {item.description ? <div className="list-desc">{item.description}</div> : null}
                    </li>
                  ))}
                </ul>
              )}
            </div>
          </section>
        )}
      </main>
    </div>
  );
}
