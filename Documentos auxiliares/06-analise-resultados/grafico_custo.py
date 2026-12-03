"""Figura do Capítulo 5: custo estimado do projeto por modelo (US$), a partir de analise.py."""
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

AQUI = Path(__file__).resolve().parent
SAIDA = AQUI.parents[1] / "figuras" / "fig06_custo_modelos.pdf"
# (empresa, modelo, total com cache, total sem cache) — valores de resultados.txt, seção 7
DADOS = [("OpenAI", "GPT-5.5", 102.09), ("Anthropic", "Claude Opus 5.5", 77.59),
         ("OpenAI", "GPT-5.4", 51.04), ("Google", "Gemini 3.1 Pro", 40.84),
         ("Anthropic", "Claude Sonnet 5.5", 38.79), ("Google", "Gemini 3.8 Flash", 14.55),
         ("Anthropic", "Claude Haiku 5.5", 1.94)]
COR = {"Google": "#257de0", "Anthropic": "#f47230", "OpenAI": "#00b894"}
TXT, TXT2 = "#191919", "#666666"
plt.rcParams.update({"font.family": "Arial", "font.size": 9})
fig, ax = plt.subplots(figsize=(6.3, 3.1))
dados = sorted(DADOS, key=lambda d: d[2])
y = range(len(dados))
ax.barh(y, [d[2] for d in dados], height=0.62, color=[COR[d[0]] for d in dados],
        edgecolor="white", linewidth=1.5, zorder=3)
for i, d in enumerate(dados):
    ax.text(d[2] + 1.2, i, f"US$ {d[2]:.2f}".replace(".", ","), va="center", fontsize=8, color=TXT)
ax.set_yticks(list(y)); ax.set_yticklabels([d[1] for d in dados], color=TXT)
ax.set_xlabel("Custo estimado do projeto (US$, com cache)", color=TXT2)
ax.set_xlim(0, 118)
ax.grid(axis="x", color="#e6e6e6", lw=0.6, zorder=0)
for s in ("top", "right", "left"): ax.spines[s].set_visible(False)
ax.spines["bottom"].set_color("#bbbbbb"); ax.tick_params(axis="y", length=0); ax.tick_params(axis="x", colors=TXT2)
from matplotlib.patches import Patch
ax.legend(handles=[Patch(color=COR[e], label=e) for e in ("Google", "Anthropic", "OpenAI")],
          loc="lower right", frameon=False, fontsize=8)
fig.tight_layout()
fig.savefig(SAIDA); fig.savefig(AQUI / "fig06_custo_modelos.png", dpi=150)
print(SAIDA)
