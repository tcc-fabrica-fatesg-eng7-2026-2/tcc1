"""Gera as tabelas LaTeX do relatório (cronograma, variações, carga por pessoa)."""
import sys
from pathlib import Path
import xml.etree.ElementTree as ET
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
import gerar_cronograma as g

base = g.agendar(g.TAREFAS, None)
real = g.agendar(g.TAREFAS, g.REAL)
nomes = {int(t.findtext(g.q("UID"))): t.findtext(g.q("Name"))
         for t in ET.parse(g.ORIGINAL).getroot().iter(g.q("Task"))}
nomes.update({k: v[0] for k, v in g.NOVAS.items()}); nomes.update(g.RENOMEAR)
ordem = []
def walk(f):
    for c in g.FASES[f]:
        ordem.append(c)
        if c in g.FASES: walk(c)
walk(1)
N = {g.DANIEL: "Daniel", g.JOSE: "José", g.LUCAS: "Lucas", g.PEDRO: "Pedro", g.RAMYRES: "Profª Ramyres"}
f = lambda x: x.strftime("%d/%m")
esc = lambda s: s.replace("&", r"\&").replace("_", r"\_").replace("%", r"\%")

def var(tid):
    bf, rf = base[tid][1], real[tid][1]
    if rf > bf: return f"+{g.conta_uteis(bf, rf) - 1}"
    if rf < bf: return f"$-${g.conta_uteis(rf, bf) - 1}"
    return "0"

L = []
for tid in ordem:
    fase = tid in g.FASES
    marco = not fase and g.TAREFAS[tid]["dur"] == 0
    bi, bf = base[tid]; ri, rf = real[tid]
    durb = "--" if marco else str(g.conta_uteis(bi, bf))
    durr = "--" if marco else str(g.conta_uteis(ri, rf))
    if fase: pct = ""
    else:
        pct = g.pct_real(tid, ri, rf) if ri <= g.DATA_STATUS else 0
        pct = f"{pct}" + r"\%"
    rec = "" if fase else ", ".join(N[r] for r in g.TAREFAS[tid].get("rec", {}))
    if len(g.TAREFAS.get(tid, {}).get("rec", {})) == 5: rec = "Equipe + orientadora"
    elif set(g.TAREFAS.get(tid, {}).get("rec", {})) == set(g.EQUIPE): rec = "Equipe"
    nome = esc(nomes[tid])
    linha = f"{nome} & {f(bi)}--{f(bf)} & {durb} & {f(ri)}--{f(rf)} & {durr} & {var(tid)} & {pct} & {rec} \\\\"
    L.append((r"\rowcolor{fundo}\textbf{" + nome + "}" + linha[len(nome):]) if fase else linha)
(AQUI / "tab_cronograma.tex").write_text("\n".join(L) + "\n", encoding="utf-8")

# carga por pessoa (horas): planejado x realizado
H = {r: [0, 0] for r in N}
for tid, t in g.TAREFAS.items():
    for r, u in t.get("rec", {}).items():
        H[r][0] += g.conta_uteis(*base[tid]) * 8 * u
        H[r][1] += g.conta_uteis(*real[tid]) * 8 * u
L = [f"{N[r]} & {round(b)} & {round(a)} & {round(a-b):+d} \\\\" for r, (b, a) in H.items()]
tb, ta = sum(v[0] for v in H.values()), sum(v[1] for v in H.values())
L.append(rf"\midrule\textbf{{Total}} & \textbf{{{round(tb)}}} & \textbf{{{round(ta)}}} & \textbf{{{round(ta-tb):+d}}} \\")
(AQUI / "tab_carga.tex").write_text("\n".join(L) + "\n", encoding="utf-8")
print(open(AQUI / "tab_carga.tex", encoding="utf-8").read())
