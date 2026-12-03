"""
Análise estatística e estimativa de custo (Capítulo 5 — Resultados).
Fontes:
  backend : Documentos auxiliares/04-metricas-consumo-e-qualidade.md (Tabela tab:metricas-sdd)
  frontend: fabrica-frontend/docs/tcc/metrics.csv e specs/*/spec.md, tasks.md
Rodar: python analise.py  (gera resultados.txt nesta pasta)
"""
from pathlib import Path
import numpy as np
from scipy import stats

OUT = []
def p(*a): OUT.append(" ".join(str(x) for x in a))

# ---------------------------------------------------------------- dados
back = dict(  # Specs 001-007
    fr=[18, 16, 16, 13, 15, 16, 18], edge=[5, 6, 6, 6, 6, 6, 6],
    tasks=[34, 29, 26, 24, 23, 22, 28], ambig=[7, 6, 4, 3, 3, 10, 8],
    tests_acum=[13, 21, 26, 33, 41, 56, 72])
front = dict(  # Specs 001-005
    fr=[20, 12, 10, 8, 6], tasks=[35, 21, 19, 13, 7],
    tests_acum=[26, 37, 43, 48, 51],  # testes da aplicação (sem os 6 do token tracker)
    tok_impl=[469476, 150335, 640692, 303693, 55880],
    art_impl=[52, 35, 30, 20, 11])
inc = lambda a: list(np.diff([0] + a))
back["tests"] = inc(back["tests_acum"]); front["tests"] = inc(front["tests_acum"])

def desc(nome, x):
    x = np.array(x, float)
    p(f"  {nome:28s} n={len(x)} soma={x.sum():.0f} média={x.mean():.2f} dp={x.std(ddof=1):.2f} "
      f"CV={100*x.std(ddof=1)/x.mean():.1f}% mín={x.min():.0f} máx={x.max():.0f} mediana={np.median(x):.1f}")

p("== 1. Estatística descritiva por especificação")
for k in ("fr", "edge", "tasks", "ambig", "tests"): desc("backend " + k, back[k])
for k in ("fr", "tasks", "tests", "tok_impl"): desc("frontend " + k, front[k])

p("\n== 2. Correlação de Spearman (monotonicidade)")
def sp(nome, x, y):
    r, pv = stats.spearmanr(x, y)
    p(f"  {nome:45s} rho={r:+.3f} p={pv:.4f} n={len(x)}")
fr_all, t_all = back["fr"] + front["fr"], back["tasks"] + front["tasks"]
sp("FRs x tarefas (back+front)", fr_all, t_all)
sp("FRs x tarefas (backend)", back["fr"], back["tasks"])
sp("FRs x tarefas (frontend)", front["fr"], front["tasks"])
sp("ambiguidades x tarefas (backend)", back["ambig"], back["tasks"])
sp("tarefas x testes novos (back+front)", t_all, back["tests"] + front["tests"])
sp("tarefas x tokens implement (frontend)", front["tasks"], front["tok_impl"])
sp("artefatos x tokens implement (frontend)", front["art_impl"], front["tok_impl"])
sp("ordem da spec x tarefas (frontend)", [1, 2, 3, 4, 5], front["tasks"])

p("\n== 3. Mann-Whitney U (backend x frontend)")
for k in ("fr", "tasks", "tests"):
    u, pv = stats.mannwhitneyu(back[k], front[k], alternative="two-sided")
    p(f"  {k:8s} U={u:.1f} p={pv:.4f} medianas {np.median(back[k]):.1f} x {np.median(front[k]):.1f}")

p("\n== 4. Razões de rastreabilidade")
p(f"  tarefas/FR  backend={sum(back['tasks'])/sum(back['fr']):.2f}  frontend={sum(front['tasks'])/sum(front['fr']):.2f}")
p(f"  testes/FR   backend={back['tests_acum'][-1]/sum(back['fr']):.2f}  frontend={front['tests_acum'][-1]/sum(front['fr']):.2f}")

p("\n== 5. Zero retrabalho em 12 specs — limite superior (Clopper-Pearson)")
n = 12
p(f"  0/{n}: IC95% bilateral [0; {1-0.025**(1/n):.3f}]  |  limite unilateral 95% = {1-0.05**(1/n):.3f}  |  regra do três = {3/n:.3f}")

# ---------------------------------------------------------------- tokens e custo
p("\n== 6. Tokens")
F = dict(inp=1_995_587, out=380_690, cache=33_381_871)  # frontend, real (metrics.csv)
chars_front = 1_056_964   # caracteres adicionados no fabrica-frontend (sem package-lock.json)
chars_back = 1_775_946    # caracteres adicionados no fabrica-backend (setup + specs 001-007)
f_code, f_doc = 558_385, 244_164 + 254_415
b_code, b_doc = 999_214, 525_725 + 251_007
k = chars_back / chars_front; k_lo, k_hi = sorted([b_doc / f_doc, b_code / f_code])
B = {x: F[x] * k for x in F}
p(f"  frontend real : entrada={F['inp']:,} saída={F['out']:,} cache={F['cache']:,} total(e+s)={F['inp']+F['out']:,}")
p(f"  fator back/front = {k:.3f} (faixa {k_lo:.2f}-{k_hi:.2f}); saída/char front = {F['out']/chars_front:.3f}")
p(f"  backend estim.: entrada={B['inp']:,.0f} saída={B['out']:,.0f} cache={B['cache']:,.0f} total(e+s)={B['inp']+B['out']:,.0f}")
T = {x: F[x] + B[x] for x in F}
p(f"  projeto       : entrada={T['inp']:,.0f} saída={T['out']:,.0f} cache={T['cache']:,.0f}")

# US$ por 1 milhão de tokens (entrada, saída); leitura de cache = 10% da entrada (premissa)
PRECOS = [
    ("Google", "Gemini 3.1 Pro (Preview)", 2.00, 12.00),
    ("Google", "Gemini 3.8 Flash", 0.75, 3.75),
    ("Anthropic", "Claude Opus 5.5", 4.00, 20.00),
    ("Anthropic", "Claude Sonnet 5.5", 2.00, 10.00),
    ("Anthropic", "Claude Haiku 5.5", 0.10, 0.50),
    ("OpenAI", "GPT-5.5", 5.00, 30.00),
    ("OpenAI", "GPT-5.4", 2.50, 15.00),
]
def custo(t, pi, po, cache_frac=0.10):
    return (t["inp"] * pi + t["cache"] * pi * cache_frac + t["out"] * po) / 1e6
p("\n== 7. Custo estimado (US$) — cache a 10% da entrada | sem cache")
p(f"  {'modelo':26s} {'front':>8s} {'back':>8s} {'total':>8s} {'tot s/cache':>12s} {'US$/FR':>7s} {'US$/teste':>9s}")
frs = sum(back["fr"]) + sum(front["fr"]); testes = 72 + 57
for emp, m, pi, po in PRECOS:
    cf, cb = custo(F, pi, po), custo(B, pi, po)
    sc = custo(T, pi, po, 1.0)
    p(f"  {m:26s} {cf:8.2f} {cb:8.2f} {cf+cb:8.2f} {sc:12.2f} {(cf+cb)/frs:7.3f} {(cf+cb)/testes:9.3f}")
p(f"  (FRs={frs}, testes={testes})")

Path(__file__).with_name("resultados.txt").write_text("\n".join(OUT) + "\n", encoding="utf-8")
print("\n".join(OUT))
