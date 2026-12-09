"""
Gera os cronogramas do ProjectLibre (formato MSPDI / XML do MS Project)
a partir do arquivo original `projectLibre/TCC.xml`.

Saídas (nesta mesma pasta):
  - TCC_planejado.xml      -> plano corrigido + linha de base, SEM progresso real
  - TCC_acompanhamento.xml -> plano corrigido + linha de base + progresso real
                              (início/término reais, % concluída) na data de status

Para alterar responsáveis, datas reais ou % concluída, edite as tabelas
TAREFAS / REAL abaixo e rode:  python gerar_cronograma.py
"""
from __future__ import annotations

import copy
import datetime as dt
import xml.etree.ElementTree as ET
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORIGINAL = AQUI.parents[1] / "projectLibre" / "TCC.xml"
NS = "http://schemas.microsoft.com/project"
ET.register_namespace("", NS)

DATA_STATUS = dt.date(2026, 12, 3)
HORAS_DIA = 8

# Recursos (UID no arquivo original)
DANIEL, JOSE, LUCAS, PEDRO, RAMYRES = 1, 2, 3, 4, 5
EQUIPE = [DANIEL, JOSE, LUCAS, PEDRO]


def d(s: str) -> dt.date:
    dia, mes = s.split("/")
    return dt.date(2026, int(mes), int(dia))


# --------------------------------------------------------------------------
# PLANO (linha de base). Duração em dias úteis (seg-sex).
# preds: tarefas antecessoras (término -> início). snet: "não iniciar antes de".
# recursos: {uid: unidades}  (0.5 = meio período, 0.05 ~ 2 h/semana)
# --------------------------------------------------------------------------
def eq(u):
    return {r: u for r in EQUIPE}


TAREFAS = {
    # 1. Iniciação — José criou o repositório no GitHub em 29/07
    3:  dict(dur=1,  snet=d("29/07"), rec={JOSE: 1.0}),
    4:  dict(dur=2,  preds=[3], rec=eq(0.5)),
    # 2. Planejamento e Pesquisa — Lucas: requisitos do sistema de calibração (VIM, ISO)
    6:  dict(dur=13, preds=[4], rec={LUCAS: 1.0, PEDRO: 0.25}),
    7:  dict(dur=12, preds=[6], rec={LUCAS: 0.5, PEDRO: 0.5, JOSE: 0.5}),
    8:  dict(dur=0,  preds=[7]),
    # 3. Capacitação — José: configuração do SDD / Spec-Kit
    10: dict(dur=25, preds=[8], rec={JOSE: 1.0, DANIEL: 0.5}),
    11: dict(dur=0,  snet=d("07/10")),
    12: dict(dur=None, snet=d("03/08"), ate=d("03/12"),
             rec={**eq(0.05), RAMYRES: 0.05}),
    # 4. Integração externa e Mock — Daniel
    14: dict(dur=15, snet=d("24/09"), rec={LUCAS: 0.5, DANIEL: 0.5}),
    15: dict(dur=2,  preds=[14], rec=eq(0.25)),
    16: dict(dur=7,  preds=[15], rec={DANIEL: 1.0}),
    17: dict(dur=0,  preds=[16]),
    18: dict(dur=8,  preds=[17], rec={DANIEL: 1.0}),
    # 5. Desenvolvimento — Daniel (backend e frontend), José (SDD)
    20: dict(dur=25, preds=[15], rec={DANIEL: 1.0, JOSE: 0.5}),
    21: dict(dur=15, preds=[17], snet=d("05/11"), rec={JOSE: 1.0, DANIEL: 0.25}),
    22: dict(dur=6,  preds=[20], rec={DANIEL: 0.5, JOSE: 0.25}),
    27: dict(dur=17, preds=[17], snet=d("05/11"), rec={DANIEL: 1.0}),
    # 6. Documentação — Pedro, Lucas e José
    24: dict(dur=35, preds=[11], snet=d("08/10"),
             rec={PEDRO: 0.5, LUCAS: 0.5, JOSE: 0.5}),
    25: dict(dur=6,  preds=[21, 24], rec={**eq(0.5), RAMYRES: 0.1}),
    26: dict(dur=0,  preds=[18, 22, 25, 27]),
    28: dict(dur=0,  preds=[26], snet=d("09/12")),
}
RENOMEAR = {19: "5. Desenvolvimento do Sistema (backend Java/Spring e frontend React)"}
NOVAS = {27: ("5.4 Desenvolvimento do frontend (React/TypeScript)", 22),
         28: ("6.4 Marco: Apresentação à banca", 26)}  # uid: (nome, inserir após)
FASES = {1: [2, 5, 9, 13, 19, 23], 2: [3, 4], 5: [6, 7, 8], 9: [10, 11, 12],
         13: [14, 15, 16, 17, 18], 19: [20, 21, 22, 27], 23: [24, 25, 26, 28]}

# --------------------------------------------------------------------------
# REALIZADO até a DATA_STATUS. Ausente = executada conforme o plano (100%).
# ini/fim: datas reais; pct: % concluída. Fonte de cada valor no README.md.
# --------------------------------------------------------------------------
REAL = {
    12: dict(pct=100),                            # reuniões até a entrega
    20: dict(fim=d("30/11")),                     # Spec 007 concluída em 30/11
    21: dict(fim=d("30/11")),                     # TDD/SpecKit specs 001-007 (29-30/11)
    22: dict(ini=d("23/11"), fim=d("30/11")),     # teste ao vivo dos containers 30/11
    27: dict(fim=d("01/12")),                     # merge das specs 001-005 do front em 01/12
    24: dict(ini=d("03/08"), fim=d("03/12")),     # 1º commit LaTeX 02/08; finalizada 03/12
    25: dict(ini=d("02/12"), fim=d("03/12")),     # revisão do professor em 02/12 + ajustes 03/12
    26: dict(),                                   # entrega final em 03/12
    28: dict(pct=0),                              # apresentação em 09/12 (futuro)
}


# ------------------------------- calendário -------------------------------
def util(x: dt.date) -> bool:
    return x.weekday() < 5


def prox_util(x: dt.date) -> dt.date:
    while not util(x):
        x += dt.timedelta(days=1)
    return x


def soma_uteis(ini: dt.date, n: int) -> dt.date:
    """Último dia de uma tarefa de n dias úteis iniciando em `ini`."""
    x, n = prox_util(ini), n - 1
    while n > 0:
        x += dt.timedelta(days=1)
        if util(x):
            n -= 1
    return x


def conta_uteis(a: dt.date, b: dt.date) -> int:
    return sum(util(a + dt.timedelta(i)) for i in range((b - a).days + 1))


def dts(x: dt.date, fim=False) -> str:
    return f"{x.isoformat()}T{'17' if fim else '08'}:00:00"


def dur(dias: float) -> str:
    return f"PT{round(dias * HORAS_DIA)}H0M0S"


# ------------------------------- agendamento ------------------------------
def agendar(tarefas: dict, real: dict | None) -> dict:
    """Retorna {id: (inicio, fim)} respeitando antecessoras, SNET e datas reais."""
    res: dict[int, tuple[dt.date, dt.date]] = {}
    pend = list(tarefas)
    while pend:
        for tid in list(pend):
            t = tarefas[tid]
            if any(p not in res for p in t.get("preds", [])):
                continue
            ini = t.get("snet", dt.date(2026, 7, 29))
            for p in t.get("preds", []):
                pf = res[p][1]
                # marco cai no dia do término da antecessora; tarefa normal, no dia útil seguinte
                ini = max(ini, pf if t["dur"] == 0 else pf + dt.timedelta(1))
            ini = prox_util(ini)
            r = (real or {}).get(tid, {})
            ini = r.get("ini", ini)
            if t["dur"] == 0:
                fim = ini
            elif t["dur"] is None:
                fim = t["ate"]
            else:
                fim = soma_uteis(ini, t["dur"])
            fim = r.get("fim", fim)
            res[tid] = (ini, fim)
            pend.remove(tid)

    def resumo(f):
        filhos = [resumo(c) if c in FASES else res[c] for c in FASES[f]]
        res[f] = (min(a for a, _ in filhos), max(b for _, b in filhos))
        return res[f]
    resumo(1)
    return res


def pct_real(tid: int, ini: dt.date, fim: dt.date) -> int:
    r = REAL.get(tid, {})
    if r.get("pct") is not None:
        return r["pct"]
    if tid == 12 or fim > DATA_STATUS:
        tot, dec = conta_uteis(ini, fim), conta_uteis(ini, DATA_STATUS)
        return max(0, min(100, round(100 * dec / tot)))
    return 100


# ------------------------------- XML --------------------------------------
def q(tag):
    return f"{{{NS}}}{tag}"


def setf(el, tag, val):
    c = el.find(q(tag))
    if c is None:
        c = ET.SubElement(el, q(tag))
    c.text = str(val)
    return c


def inserir_apos(el, ref_tag, novo):
    filhos = list(el)
    idx = next(i for i, c in enumerate(filhos) if c.tag == q(ref_tag))
    el.insert(idx + 1, novo)


def inserir_tarefas_novas(proj):
    """Cria as tarefas de NOVAS (cópia da tarefa de referência) e renumera os IDs."""
    tasks = proj.find(q("Tasks"))
    id0 = int(tasks.find(q("Task")).findtext(q("ID")))
    for uid, (nome, apos) in NOVAS.items():
        filhos = list(tasks)
        ref = next(t for t in filhos if t.findtext(q("UID")) == str(apos))
        nova = copy.deepcopy(ref)
        setf(nova, "UID", uid)
        setf(nova, "Name", nome)
        num = ref.findtext(q("OutlineNumber")).split(".")
        num[-1] = str(int(num[-1]) + 1)
        setf(nova, "OutlineNumber", ".".join(num))
        if nova.find(q("WBS")) is not None:
            setf(nova, "WBS", ".".join(num))
        tasks.insert(filhos.index(ref) + 1, nova)
    for i, t in enumerate(tasks.findall(q("Task"))):
        setf(t, "ID", id0 + i)
        if int(t.findtext(q("UID"))) in RENOMEAR:
            setf(t, "Name", RENOMEAR[int(t.findtext(q("UID")))])


def vinculo_ok(datas, pred, tid):
    """Término->início compatível com as datas: senão o ProjectLibre empurra a tarefa."""
    pf, ini = datas[pred][1], datas[tid][0]
    return ini >= pf if TAREFAS[tid]["dur"] == 0 else ini > pf


def gerar(com_real: bool, saida: Path):
    arv = ET.parse(ORIGINAL)
    proj = arv.getroot()
    inserir_tarefas_novas(proj)
    base = agendar(TAREFAS, None)
    atual = agendar(TAREFAS, REAL) if com_real else base

    setf(proj, "CurrencySymbol", "R$")
    setf(proj, "StartDate", dts(atual[1][0]))
    setf(proj, "FinishDate", dts(atual[1][1], True))
    setf(proj, "CurrentDate", dts(DATA_STATUS, True))
    if com_real:
        sd = ET.Element(q("StatusDate"))
        sd.text = dts(DATA_STATUS, True)
        inserir_apos(proj, "CurrentDate", sd)

    for tk in proj.find(q("Tasks")).findall(q("Task")):
        tid = int(tk.findtext(q("UID")))
        if tid == 0 or tid not in base:
            continue
        b_ini, b_fim = base[tid]
        ini, fim = atual[tid]
        resumo = tid in FASES
        marco = not resumo and TAREFAS[tid]["dur"] == 0
        b_dias = 0 if marco else conta_uteis(b_ini, b_fim)
        dias = 0 if marco else conta_uteis(ini, fim)

        setf(tk, "Start", dts(ini))
        setf(tk, "Finish", dts(fim, not marco) if not marco else dts(fim, True))
        if marco:
            setf(tk, "Start", dts(fim, True))
        setf(tk, "Duration", dur(dias))
        setf(tk, "Milestone", int(marco))

        # restrição "Não iniciar antes de" (4)
        snet = None if resumo else TAREFAS[tid].get("snet")
        if com_real and not resumo:
            snet = ini  # fixa o início real/previsto: o ProjectLibre não importa o início real
        setf(tk, "ConstraintType", 4 if snet else 0)
        setf(tk, "ConstraintDate", dts(snet) if snet else "1970-01-01T00:00:00")

        # antecessoras: remove as antigas e recria
        for pl in tk.findall(q("PredecessorLink")):
            tk.remove(pl)
        for old in tk.findall(q("Baseline")):
            tk.remove(old)
        ancora = "LevelingDelayFormat"
        filhos_tags = [c.tag for c in tk]
        pos = filhos_tags.index(q("Active")) if q("Active") in filhos_tags else len(tk)
        novos = []
        if not resumo:
            for p in TAREFAS[tid].get("preds", []):
                if com_real and not vinculo_ok(atual, p, tid):
                    continue  # o realizado contrariou a dependência (ex.: monografia antes do modelo)
                pl = ET.Element(q("PredecessorLink"))
                for k, v in (("PredecessorUID", p), ("Type", 1), ("CrossProject", 0)):
                    ET.SubElement(pl, q(k)).text = str(v)
                novos.append(pl)
        bl = ET.Element(q("Baseline"))
        for k, v in (("Number", 0), ("Start", dts(b_ini) if not marco else dts(b_fim, True)),
                     ("Finish", dts(b_fim, True)), ("Duration", dur(b_dias)),
                     ("DurationFormat", 7)):
            ET.SubElement(bl, q(k)).text = str(v)
        novos.append(bl)
        for i, n in enumerate(novos):
            tk.insert(pos + i, n)

        # progresso real
        if com_real and not resumo:
            pct = pct_real(tid, ini, fim)
            if ini > DATA_STATUS:
                pct = 0
            setf(tk, "PercentComplete", pct)
            setf(tk, "PercentWorkComplete", pct)
            setf(tk, "RemainingDuration", dur(dias * (100 - pct) / 100))
            extras = []
            if pct > 0:
                extras.append(("ActualStart", dts(ini) if not marco else dts(fim, True)))
            if pct == 100:
                extras.append(("ActualFinish", dts(fim, True)))
            extras.append(("ActualDuration", dur(dias * pct / 100)))
            for old in ("ActualStart", "ActualFinish", "ActualDuration"):
                for o in tk.findall(q(old)):
                    tk.remove(o)
            for k, v in reversed(extras):
                e = ET.Element(q(k))
                e.text = v
                inserir_apos(tk, "PercentWorkComplete", e)
        else:
            setf(tk, "PercentComplete", 0)
            setf(tk, "PercentWorkComplete", 0)
            setf(tk, "RemainingDuration", dur(dias))

    # atribuições: descarta as "Não atribuído" e recria
    asg_root = proj.find(q("Assignments"))
    for a in list(asg_root):
        asg_root.remove(a)
    uid = 1
    for tid, t in TAREFAS.items():
        for rid, un in t.get("rec", {}).items():
            b_ini, b_fim = base[tid]
            ini, fim = atual[tid]
            b_trab = conta_uteis(b_ini, b_fim) * HORAS_DIA * un
            trab = conta_uteis(ini, fim) * HORAS_DIA * un
            pct = pct_real(tid, ini, fim) if com_real else 0
            a = ET.SubElement(asg_root, q("Assignment"))
            campos = [("UID", uid), ("TaskUID", tid), ("ResourceUID", rid),
                      ("PercentWorkComplete", pct)]
            if com_real and pct == 100:
                campos.append(("ActualFinish", dts(fim, True)))
            if com_real and pct > 0:
                campos.append(("ActualStart", dts(ini)))
            campos += [("ActualWork", f"PT{round(trab * pct / 100)}H0M0S"),
                       ("Finish", dts(fim, True)), ("HasFixedRateUnits", 1),
                       ("FixedMaterial", 0),
                       ("RemainingWork", f"PT{round(trab * (100 - pct) / 100)}H0M0S"),
                       ("Start", dts(ini)), ("Units", un),
                       ("Work", f"PT{round(trab)}H0M0S"), ("WorkContour", 0)]
            for k, v in campos:
                ET.SubElement(a, q(k)).text = str(v)
            bl = ET.SubElement(a, q("Baseline"))
            for k, v in (("Number", 0), ("Start", dts(b_ini)), ("Finish", dts(b_fim, True)),
                         ("Work", f"PT{round(b_trab)}H0M0S")):
                ET.SubElement(bl, q(k)).text = str(v)
            # O ProjectLibre ignora % concluída / início real da tarefa na importação:
            # o progresso só entra como trabalho real distribuído por dia (Type 2).
            if com_real and pct > 0:
                ate = min(fim, DATA_STATUS) if pct < 100 else fim
                x = ini
                while x <= ate:
                    if util(x):
                        tp = ET.SubElement(a, q("TimephasedData"))
                        for k, v in (("Type", 2), ("UID", uid), ("Start", dts(x)),
                                     ("Finish", dts(x, True)), ("Unit", 2),
                                     ("Value", f"PT{HORAS_DIA * un:g}H0M0S")):
                            ET.SubElement(tp, q(k)).text = str(v)
                    x += dt.timedelta(1)
            uid += 1

    ET.indent(arv, space="    ")
    arv.write(saida, encoding="UTF-8", xml_declaration=True)
    return base, atual


if __name__ == "__main__":
    gerar(False, AQUI / "TCC_planejado.xml")
    base, atual = gerar(True, AQUI / "TCC_acompanhamento.xml")
    nomes = {t.findtext(q("UID")): t.findtext(q("Name"))
             for t in ET.parse(ORIGINAL).getroot().iter(q("Task"))}
    nomes.update({str(k): v[0] for k, v in NOVAS.items()})
    nomes.update({str(k): v for k, v in RENOMEAR.items()})
    print(f"{'ID':>3} {'Tarefa':48} {'Base ini':>10} {'Base fim':>10} {'Real ini':>10} {'Real fim':>10} {'%':>4}")
    for tid in sorted(base):
        bi, bf = base[tid]
        ai, af = atual[tid]
        pct = "" if tid in FASES else pct_real(tid, ai, af) if ai <= DATA_STATUS else 0
        print(f"{tid:>3} {nomes[str(tid)][:48]:48} {bi:%d/%m} {'':>4} {bf:%d/%m} {'':>4} "
              f"{ai:%d/%m} {'':>4} {af:%d/%m} {'':>4} {pct!s:>4}")
