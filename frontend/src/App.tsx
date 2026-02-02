import { useEffect, useMemo, useState } from "react";
import {
  changePassword,
  createItem,
  getProfile,
  listItems,
  login,
  refreshToken,
  updateItem,
  type Item,
  type Tokens,
  type UserProfile
} from "./api";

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
  const [profile, setProfile] = useState<UserProfile | null>(null);
  const [itemName, setItemName] = useState("");
  const [itemDesc, setItemDesc] = useState("");
  const [editingId, setEditingId] = useState<number | null>(null);
  const [editName, setEditName] = useState("");
  const [editDesc, setEditDesc] = useState("");
  const [currentPassword, setCurrentPassword] = useState("");
  const [newPassword, setNewPassword] = useState("");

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

  useEffect(() => {
    if (!isAuthenticated) return;
    getProfile(tokens!.access_token)
      .then(setProfile)
      .catch((err) => setError(err.message));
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

  async function handleEditItem(e: React.FormEvent) {
    e.preventDefault();
    if (!tokens || editingId === null) return;
    setError(null);
    setLoading(true);
    try {
      const updated = await updateItem(tokens.access_token, editingId, {
        name: editName || undefined,
        description: editDesc || undefined
      });
      setItems((prev) => prev.map((item) => (item.id === updated.id ? updated : item)));
      setEditingId(null);
      setEditName("");
      setEditDesc("");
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
    setProfile(null);
  }

  async function handleChangePassword(e: React.FormEvent) {
    e.preventDefault();
    if (!tokens) return;
    setError(null);
    setLoading(true);
    try {
      await changePassword(tokens.access_token, currentPassword, newPassword);
      setCurrentPassword("");
      setNewPassword("");
    } catch (err: any) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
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
              <h2>Meu Perfil</h2>
              {profile ? (
                <div className="profile">
                  <div><strong>Email:</strong> {profile.email}</div>
                  <div><strong>Role:</strong> {profile.role}</div>
                  <div><strong>Ativo:</strong> {profile.is_active ? "Sim" : "Não"}</div>
                </div>
              ) : (
                <p>Carregando perfil...</p>
              )}
              <form onSubmit={handleChangePassword} className="form">
                <label>
                  Senha atual
                  <input type="password" value={currentPassword} onChange={(e) => setCurrentPassword(e.target.value)} required />
                </label>
                <label>
                  Nova senha
                  <input type="password" value={newPassword} onChange={(e) => setNewPassword(e.target.value)} required minLength={8} />
                </label>
                <button className="btn" type="submit" disabled={loading}>
                  {loading ? "Atualizando..." : "Atualizar senha"}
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
                      <div className="list-actions">
                        <button
                          className="btn ghost"
                          onClick={() => {
                            setEditingId(item.id);
                            setEditName(item.name);
                            setEditDesc(item.description || "");
                          }}
                        >
                          Editar
                        </button>
                      </div>
                    </li>
                  ))}
                </ul>
              )}
            </div>
            {editingId !== null ? (
              <div className="card">
                <h2>Editar Item</h2>
                <form onSubmit={handleEditItem} className="form">
                  <label>
                    Nome
                    <input value={editName} onChange={(e) => setEditName(e.target.value)} />
                  </label>
                  <label>
                    Descrição
                    <textarea value={editDesc} onChange={(e) => setEditDesc(e.target.value)} rows={4} />
                  </label>
                  <div className="actions">
                    <button className="btn" type="submit" disabled={loading}>
                      {loading ? "Salvando..." : "Salvar"}
                    </button>
                    <button
                      className="btn ghost"
                      type="button"
                      onClick={() => {
                        setEditingId(null);
                        setEditName("");
                        setEditDesc("");
                      }}
                    >
                      Cancelar
                    </button>
                  </div>
                </form>
              </div>
            ) : null}
          </section>
        )}
      </main>
    </div>
  );
}
