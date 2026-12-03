"""Gera o Gantt planejado x realizado (figura do relatório) a partir de gerar_cronograma.py."""
import sys, datetime as dt
from pathlib import Path
import xml.etree.ElementTree as ET
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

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

# --retrato: versão vertical para a monografia (página em retrato, ABNT) -> tcc1/figuras/
RETRATO = "--retrato" in sys.argv
TAM_NOME = 40 if RETRATO else 58
AZUL, CINZA, TXT, TXT2 = "#257de0", "#767676", "#191919", "#666666"
plt.rcParams.update({"font.family": "Arial", "font.size": 6.5 if RETRATO else 8})
fig, ax = plt.subplots(figsize=(6.3, 9.0) if RETRATO else (13.5, 8.2))
um = dt.timedelta(days=1)
for i, tid in enumerate(ordem):
    y = -i
    fase = tid in g.FASES
    marco = not fase and g.TAREFAS[tid]["dur"] == 0
    bi, bf = base[tid]; ri, rf = real[tid]
    if fase:
        ax.barh(y, (rf + um - ri).days, left=ri, height=0.22, color=TXT, zorder=3)
    elif marco:
        feito = ri <= g.DATA_STATUS
        ax.plot(bf, y - 0.17, marker="D", ms=6, color=CINZA, mec="white", mew=1.2, zorder=3)
        ax.plot(rf, y + 0.12, marker="D", ms=8, color=AZUL if feito else "white",
                mec=AZUL, mew=1.5, zorder=4)
    else:
        ax.barh(y - 0.17, (bf + um - bi).days, left=bi, height=0.22, color=CINZA, ec="white", lw=0.8, zorder=3)
        ax.barh(y + 0.12, (rf + um - ri).days, left=ri, height=0.34, color=AZUL, ec="white", lw=0.8, zorder=3)
        atraso = g.conta_uteis(bf, rf) - 1 if rf > bf else 0
        if atraso:
            ax.text(max(rf, g.DATA_STATUS) + 3 * um, y + 0.12, f"+{atraso} d.u.", va="center", fontsize=7, color=TXT)
ax.set_yticks([-i for i in range(len(ordem))])
import textwrap
if RETRATO:  # quebra em duas linhas em vez de cortar o nome
    ax.set_yticklabels([chr(10).join(textwrap.wrap(nomes[t], 40)) for t in ordem], linespacing=1.15)
else:
    ax.set_yticklabels([nomes[t] if len(nomes[t]) <= TAM_NOME else nomes[t][:TAM_NOME - 1].rstrip() + "…"
                        for t in ordem])
for lab, tid in zip(ax.get_yticklabels(), ordem):
    lab.set_fontweight("bold" if tid in g.FASES else "normal")
    lab.set_color(TXT)
ax.set_ylim(-len(ordem) + 0.4, 0.6)
ax.set_xlim(dt.date(2026, 7, 27), dt.date(2026, 12, 24) if RETRATO else dt.date(2026, 12, 16))
ax.xaxis.set_major_locator(mdates.MonthLocator())
ax.xaxis.set_minor_locator(mdates.WeekdayLocator(byweekday=0))
MESES = "jan fev mar abr mai jun jul ago set out nov dez".split()
ax.xaxis.set_major_formatter(plt.FuncFormatter(
    lambda v, _: MESES[mdates.num2date(v).month - 1] + ("" if RETRATO else "/2026")))
ax.grid(axis="x", which="both", color="#e6e6e6", lw=0.6, zorder=0)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#bbbbbb")
ax.tick_params(axis="y", length=0); ax.tick_params(axis="x", colors=TXT2)
ax.axvline(g.DATA_STATUS + um * 0.7, color=TXT, lw=1, ls=(0, (3, 2)), zorder=2)
ax.text(g.DATA_STATUS + um * 0.7, 0.9, "data de status 03/12 ", fontsize=7, color=TXT, va="bottom",
        ha="right" if RETRATO else "center")
from matplotlib.patches import Patch
from matplotlib.lines import Line2D
ax.legend(handles=[Patch(color=CINZA, label="Linha de base (planejado)"),
                   Patch(color=AZUL, label="Realizado"),
                   Patch(color=TXT, label="Fase (resumo)"),
                   Line2D([], [], marker="D", ls="", color=AZUL, label="Marco concluído"),
                   Line2D([], [], marker="D", ls="", mfc="white", mec=AZUL, label="Marco futuro")],
          loc="upper center", bbox_to_anchor=(0.45, -0.04 if RETRATO else -0.05),
          ncol=3 if RETRATO else 5, frameon=False, fontsize=7 if RETRATO else 8)
fig.tight_layout()
if RETRATO:
    destino = AQUI.parents[2] / "figuras" / "fig07_cronograma_gantt.pdf"
    fig.savefig(destino); fig.savefig(AQUI / "gantt_retrato.png", dpi=160)
else:
    fig.savefig(AQUI / "gantt.pdf"); fig.savefig(AQUI / "gantt.png", dpi=160)
