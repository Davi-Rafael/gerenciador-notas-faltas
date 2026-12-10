import { useState, useEffect } from "react";

const API = "http://localhost:8000";

function media(d) {
  if (d.nota1 == null || d.nota2 == null || d.nota3 == null) return "-";
  return Math.round(((d.nota1 + d.nota2 + d.nota3) / 3) * 100) / 100;
}

function App() {
  const [disciplinas, setDisciplinas] = useState([]);

  async function carregar() {
    const resp = await fetch(`${API}/disciplinas`);
    const dados = await resp.json();
    setDisciplinas(dados);
  }

  async function apagar(id) {
    await fetch(`${API}/disciplinas/${id}`, { method: "DELETE" });
    carregar();
  }

  const vazio = { nome: "", nota1: "", nota2: "", nota3: "", faltas: 0, total_aulas: "" };
  const [form, setForm] = useState(vazio);
  const [erro, setErro] = useState("");

  function mudar(e) {
    setForm({ ...form, [e.target.name]: e.target.value });
  }

  function paraNumero(v) {
    return v === "" ? null : Number(v);
  }

  async function criar(e) {
    e.preventDefault();
    const corpo = {
      nome: form.nome,
      nota1: paraNumero(form.nota1),
      nota2: paraNumero(form.nota2),
      nota3: paraNumero(form.nota3),
      faltas: Number(form.faltas),
      total_aulas: Number(form.total_aulas),
    };
    const resp = await fetch(`${API}/disciplinas`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(corpo),
    });
    if (resp.ok) {
      setForm(vazio);
      setErro("");
      carregar();
    } else {
      setErro("Dados inválidos. Confira as notas (0 a 10) e o total de aulas.");
    }
  }

  useEffect(() => {
    carregar();
  }, []);

  return (
    <div>
      <h1>Minhas disciplinas</h1>
      <form onSubmit={criar}>
        <input name="nome" placeholder="Nome" value={form.nome} onChange={mudar} required />
        <input name="nota1" type="number" step="0.1" placeholder="Nota 1" value={form.nota1} onChange={mudar} />
        <input name="nota2" type="number" step="0.1" placeholder="Nota 2" value={form.nota2} onChange={mudar} />
        <input name="nota3" type="number" step="0.1" placeholder="Nota 3" value={form.nota3} onChange={mudar} />
        <input name="faltas" type="number" placeholder="Faltas" value={form.faltas} onChange={mudar} />
        <input name="total_aulas" type="number" placeholder="Total de aulas" value={form.total_aulas} onChange={mudar} required />
        <button type="submit">Adicionar</button>
      </form>
{erro && <p>{erro}</p>}
      <ul>
        {disciplinas.map((d) => (
          <li key={d.id}>
            {d.nome} | notas: {d.nota1 ?? "-"} / {d.nota2 ?? "-"} / {d.nota3 ?? "-"} | Nota Final: {media(d)} |
            faltas: {d.faltas}/{d.total_aulas} | Porcentagem de Faltas: {Math.round((d.faltas/d.total_aulas)*100)}%
            <button onClick={() => apagar(d.id)}>Apagar</button>
          </li>
        ))}
      </ul>
    </div>
  );
}

export default App;