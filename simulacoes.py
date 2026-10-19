"""Simulações animadas (botão ▶️) do Multiverso.

1. fig_escolha: no mapa, passo a passo, como saímos de 40 cidades para as 3 cidades
   testadas e, depois, quem forma a gêmea de cada uma.
2. fig_montagem_gemea: o algoritmo ajustando os pesos de uma gêmea, chute a chute,
   até ela imitar a cidade testada antes da TV.

Tudo sai dos resultados reais do projeto (seleção de mercados e pesos do motor).
"""
from __future__ import annotations

import numpy as np
import pandas as pd
import plotly.graph_objects as go
from plotly.colors import sample_colorscale
from plotly.subplots import make_subplots

AZUL_ESCURO, AZUL, AZUL_CLARO, CORAL, CINZA = "#0B2545", "#1F6FEB", "#8DB8F2", "#E4572E", "#A0AEC0"
VERDE, CINZA_CLARO = "#14A38B", "#D5DCE6"


def _n(x, casas=1, lang="pt"):
    s = f"{x:.{casas}f}"
    return s.replace(".", ",") if lang == "pt" else s


def _botoes(lang, duracao, y=-0.04):
    """Botões ▶️ / ⏸ e a régua de passos usados nas duas animações."""
    pt = lang == "pt"
    play = dict(label="▶️ Play", method="animate",
                args=[None, dict(frame=dict(duration=duracao, redraw=True), transition=dict(duration=0),
                                 fromcurrent=True, mode="immediate")])
    pausa = dict(label="⏸ " + ("Pausar" if pt else "Pause"), method="animate",
                 args=[[None], dict(frame=dict(duration=0, redraw=False), mode="immediate")])
    return [dict(type="buttons", direction="left", x=0, y=y, xanchor="left", yanchor="top",
                 pad=dict(r=8, t=0), showactive=False, buttons=[play, pausa])]


def _regua(nomes, rotulo, lang, y=-0.02):
    return [dict(active=0, x=0.2, len=0.8, y=y, yanchor="top", pad=dict(t=0, b=0),
                 currentvalue=dict(prefix=rotulo, font=dict(size=13)),
                 steps=[dict(label=n, method="animate",
                             args=[[n], dict(frame=dict(duration=0, redraw=True), mode="immediate",
                                             transition=dict(duration=0))]) for n in nomes])]


# ---------------------------------------------------------------------------
# 1. Do Brasil às 3 cidades (e às gêmeas)
# ---------------------------------------------------------------------------
def roteiro_escolha(cid, indiv, grupos, tratadas, n_finalistas=14, teto=12.0):
    """Escolhe, nos resultados reais, um exemplo de grupo reprovado em cada filtro."""
    reg = cid.set_index("cidade")["regiao"]
    fin = indiv.head(n_finalistas)["cidade"].tolist()
    g = grupos.assign(cidades=grupos["grupo"].str.split(" + ", regex=False))
    escolhido = g.iloc[0]
    # um grupo que nem é formado: 2 cidades da mesma região
    mesma = None
    for cd in tratadas:
        par = [f for f in fin if f not in tratadas and reg[f] == reg[cd]]
        if par:
            mesma = [x for x in tratadas if x != cd][:1] + [cd, par[0]]
            break
    caro = g[~g["cabe_orcamento"]].iloc[0] if (~g["cabe_orcamento"]).any() else None
    mde_alto = g[g["cabe_orcamento"] & (g["mde_pct"] > escolhido["mde_pct"])].iloc[0]
    alarme = g[g["cabe_orcamento"] & (g["mde_pct"] == escolhido["mde_pct"]) & (g["falso_positivo"] > 0)].iloc[0]
    return dict(finalistas=fin, escolhido=escolhido, mesma=mesma, caro=caro, mde_alto=mde_alto, alarme=alarme,
                regiao=reg, teto=teto)


def fig_escolha(cid, indiv, grupos, pesos, tratadas, cores, contorno, lang="pt", n_finalistas=14, teto=12.0):
    pt = lang == "pt"
    d = lambda x, k=1: _n(x, k, lang)  # noqa: E731
    R = roteiro_escolha(cid, indiv, grupos, tratadas, n_finalistas, teto)
    m = cid.set_index("cidade")
    nomes = [c for c in m.index if c not in tratadas] + list(tratadas)   # estrelas desenhadas por cima
    mde = indiv.set_index("cidade")["mde_pct"]
    fin, reg = R["finalistas"], R["regiao"]
    excluidas = [c for c in nomes if c not in mde.index]          # SP e Rio
    W = pesos * 100
    dono = W.idxmax(axis=1).where(W.max(axis=1) > 0.5)

    # cor de cada cidade pelo MDE (verde = silenciosa, vermelho = barulhenta)
    lo, hi = mde.min(), mde.max()
    escala = [[0, VERDE], [0.5, "#E0A100"], [1, CORAL]]
    posto = mde.rank(method="average", pct=True)          # pela posição no ranking: as cores ficam bem separadas
    posto = (posto - posto.min()) / (posto.max() - posto.min())
    cor_mde = {c: sample_colorscale(escala, [posto[c]])[0] for c in mde.index}

    def quadro(cor, tam, simb, hover, linha_xy=None, linha_cor=CINZA, rotulos=None, titulo=""):
        lx, ly = linha_xy if linha_xy else ([None], [None])
        # nomes das cidades como anotações (texto animado do plotly falha em alguns quadros)
        # uma anotação fixa por cidade (o plotly junta anotações dos quadros pela posição na lista)
        rot = rotulos or {}
        notas = [dict(x=m.loc[c, "lon"], y=m.loc[c, "lat"], text=rot.get(c, " "), visible=c in rot, showarrow=False,
                      xanchor="right" if m.loc[c, "lon"] > -40 else "left",   # litoral: nome do lado de dentro
                      xshift=-9 if m.loc[c, "lon"] > -40 else 9,
                      font=dict(size=11, color=AZUL_ESCURO), bgcolor="rgba(255,255,255,0.65)")
                 for c in nomes]
        return [
            go.Scatter(x=lx, y=ly, mode="lines", line=dict(color=linha_cor, width=3), hoverinfo="skip"),
            go.Scatter(x=m.loc[nomes, "lon"], y=m.loc[nomes, "lat"], mode="markers",
                       marker=dict(color=[cor[c] for c in nomes], size=[tam[c] for c in nomes],
                                   symbol=[simb.get(c, "circle") for c in nomes],
                                   line=dict(color="white", width=1)),
                       hovertext=[hover.get(c, c) for c in nomes], hoverinfo="text"),
        ], titulo, notas

    def triangulo(grupo):
        xs, ys = [], []
        for c in list(grupo) + [grupo[0]]:
            xs.append(m.loc[c, "lon"]); ys.append(m.loc[c, "lat"])
        return xs, ys

    base_cor = {c: AZUL for c in nomes}
    base_tam = {c: 9 for c in nomes}
    quadros = []

    # Passo 1 — todas
    quadros.append(quadro(base_cor, base_tam, {}, {c: f"{c} ({reg[c]})" for c in nomes},
                          titulo=("<b>1. Ponto de partida:</b> 40 cidades com o histórico de contas de jan a abr, "
                                  "sem TV em lugar nenhum" if pt else
                                  "<b>1. Starting point:</b> 40 cities with Jan–Apr account history, no TV anywhere")))
    # Passo 2 — SP e Rio fora
    cor = {c: (CINZA if c in excluidas else AZUL) for c in nomes}
    simb = {c: "x" for c in excluidas}
    quadros.append(quadro(cor, {c: (13 if c in excluidas else 9) for c in nomes}, simb,
                          {c: c + (" — fora: TV cara demais" if pt else " — out: TV too expensive") if c in excluidas
                           else c for c in nomes}, rotulos={c: c for c in excluidas},
                          titulo=("<b>2.</b> São Paulo e Rio saem do sorteio: a TV lá é cara demais para um teste "
                                  "(mas continuam podendo entrar nas gêmeas)" if pt else
                                  "<b>2.</b> São Paulo and Rio leave the draw: TV there is too expensive for a test "
                                  "(they can still join the twins)")))
    # Passo 3 — ensaios em cada cidade sozinha (cor = MDE)
    cor = {c: (CINZA_CLARO if c in excluidas else cor_mde[c]) for c in nomes}
    hov = {c: (f"{c}: MDE {d(mde[c])}%" if c in mde.index else c) for c in nomes}
    quadros.append(quadro(cor, {c: 11 for c in nomes}, simb, hov,
                          titulo=(f"<b>3.</b> Ensaios no passado com cada cidade sozinha. "
                                  f"<span style='color:{VERDE}'>Verde</span> = percebe efeitos pequenos "
                                  f"(MDE {d(lo)}%) · <span style='color:{CORAL}'>vermelho</span> = barulhenta "
                                  f"(MDE {d(hi)}%)" if pt else
                                  f"<b>3.</b> Past rehearsals with each city alone. "
                                  f"<span style='color:{VERDE}'>Green</span> = notices small effects "
                                  f"({d(lo)}% MDE) · <span style='color:{CORAL}'>red</span> = noisy ({d(hi)}% MDE)")))
    # Passo 4 — 14 finalistas
    cor = {c: (AZUL if c in fin else CINZA_CLARO) for c in nomes}
    tam = {c: (14 if c in fin else 7) for c in nomes}
    quadros.append(quadro(cor, tam, simb, hov, rotulos={c: c for c in fin},
                          titulo=(f"<b>4.</b> As {len(fin)} mais silenciosas (menor MDE) viram finalistas"
                                  if pt else f"<b>4.</b> The {len(fin)} quietest (lowest MDE) become finalists")))

    # Passo 5+ — testando grupos de 3
    def passo_grupo(grupo, ok, titulo):
        cor_g = {c: ((VERDE if ok else CORAL) if c in grupo else (AZUL_CLARO if c in fin else CINZA_CLARO))
                 for c in nomes}
        tam_g = {c: (18 if c in grupo else (10 if c in fin else 6)) for c in nomes}
        return quadro(cor_g, tam_g, simb, hov, linha_xy=triangulo(grupo), linha_cor=VERDE if ok else CORAL,
                      rotulos={c: c for c in grupo}, titulo=titulo)

    k = 5
    if R["mesma"]:
        g = R["mesma"]
        rr = [reg[c] for c in g]
        rep = max(set(rr), key=rr.count)
        quadros.append(passo_grupo(g, False, (
            f"<b>{k}. Montando grupos de 3.</b> ❌ {' + '.join(g)}: duas cidades do {rep} → nem entra. "
            f"Uma chuva forte no {rep} estragaria o teste inteiro" if pt else
            f"<b>{k}. Building groups of 3.</b> ❌ {' + '.join(g)}: two cities in the {rep} → not even formed. "
            f"A storm in the {rep} would ruin the whole test")))
        k += 1
    if R["caro"] is not None:
        g = R["caro"]
        quadros.append(passo_grupo(g["cidades"], False, (
            f"<b>{k}.</b> ❌ {g['grupo']}: cobre {d(g['custo_pct'])}% da população → passa do teto de "
            f"{d(teto, 0)}% do orçamento" if pt else
            f"<b>{k}.</b> ❌ {g['grupo']}: covers {d(g['custo_pct'])}% of the population → above the "
            f"{d(teto, 0)}% budget cap")))
        k += 1
    g = R["mde_alto"]
    quadros.append(passo_grupo(g["cidades"], False, (
        f"<b>{k}.</b> ❌ {g['grupo']}: cabe no bolso, mas só enxerga efeitos a partir de {d(g['mde_pct'])}% "
        f"(MDE) → deixaria passar um efeito pequeno" if pt else
        f"<b>{k}.</b> ❌ {g['grupo']}: fits the budget, but only sees effects from {d(g['mde_pct'])}% (MDE) "
        f"→ would miss a small effect")))
    k += 1
    g = R["alarme"]
    quadros.append(passo_grupo(g["cidades"], False, (
        f"<b>{k}.</b> ❌ {g['grupo']}: MDE de {d(g['mde_pct'])}%, mas deu alarme falso em "
        f"{d(g['falso_positivo'] * 100, 0)}% dos ensaios sem efeito" if pt else
        f"<b>{k}.</b> ❌ {g['grupo']}: {d(g['mde_pct'])}% MDE, but raised a false alarm in "
        f"{d(g['falso_positivo'] * 100, 0)}% of the no-effect rehearsals")))
    k += 1
    g = R["escolhido"]
    quadros.append(passo_grupo(g["cidades"], True, (
        f"<b>{k}.</b> ✅ {g['grupo']}: uma por região, {d(g['custo_pct'])}% da população, MDE de "
        f"{d(g['mde_pct'])}% e zero alarme falso → <b>escolhido</b>" if pt else
        f"<b>{k}.</b> ✅ {g['grupo']}: one per region, {d(g['custo_pct'])}% of the population, "
        f"{d(g['mde_pct'])}% MDE and zero false alarms → <b>chosen</b>")))
    k += 1

    # Penúltimo — as 3 escolhidas, cada uma com sua cor
    cor = {c: (cores[c] if c in tratadas else CINZA_CLARO) for c in nomes}
    tam = {c: (24 if c in tratadas else 7) for c in nomes}
    simb_t = {c: "star" for c in tratadas}   # SP e Rio voltam a ser bolinha: podem entrar nas gêmeas
    quadros.append(quadro(cor, tam, simb_t, hov, rotulos={c: f"<b>{c}</b>" for c in tratadas},
                          titulo=(f"<b>{k}.</b> TV no ar em {', '.join(tratadas[:-1])} e {tratadas[-1]} por 28 dias. Cada uma vai ganhar "
                                  "a sua cidade gêmea" if pt else
                                  f"<b>{k}.</b> TV on air in {', '.join(tratadas[:-1])} and {tratadas[-1]} for 28 days. Each one will get "
                                  "its own twin city")))
    k += 1
    # Último — as doadoras de cada gêmea
    cor, tam, hov_w = {}, {}, {}
    for c in nomes:
        if c in tratadas:
            cor[c], tam[c] = cores[c], 24
        elif pd.notna(dono.get(c)):
            cor[c], tam[c] = cores[dono[c]], 8 + W.loc[c, dono[c]] * 1.2
        else:
            cor[c], tam[c] = CINZA_CLARO, 6
        if c in W.index:
            det = ", ".join(f"{t}: {d(v)}%" for t, v in W.loc[c].items() if v > 0.5)
            hov_w[c] = f"{c} — " + (("peso na gêmea de " if pt else "weight in twin of ") + det if det else
                                    ("não entrou em nenhuma gêmea" if pt else "not in any twin"))
        else:
            hov_w[c] = c
    rot = {c: f"<b>{c}</b>" for c in tratadas}
    rot.update({c: c for c in W.index if W.loc[c].max() >= 12})
    quadros.append(quadro(cor, tam, simb_t, hov_w, rotulos=rot,
                          titulo=(f"<b>{k}.</b> As gêmeas: cada bolinha é uma cidade sem TV, na cor da gêmea em que "
                                  "mais pesa (maior = pesa mais). Gêmea não precisa ser vizinha" if pt else
                                  f"<b>{k}.</b> The twins: each dot is a non-TV city, in the color of the twin where it "
                                  "weighs most (bigger = heavier). A twin needn't be a neighbor")))

    rotulos = [f"{i + 1}" for i in range(len(quadros))]
    lon, lat = zip(*contorno)
    fundo = go.Scatter(x=lon, y=lat, mode="lines", line=dict(color=CINZA, width=1), fill="toself",
                       fillcolor="rgba(141,184,242,0.08)", hoverinfo="skip")
    dados0, tit0, notas0 = quadros[0]
    fig = go.Figure(data=[fundo, *dados0],
                    frames=[go.Frame(name=n, data=dd, traces=[1, 2], layout=dict(title_text=tt, annotations=nn))
                            for n, (dd, tt, nn) in zip(rotulos, quadros)])
    fig.update_xaxes(visible=False, range=[-75, -33])
    fig.update_yaxes(visible=False, range=[-34.5, 6], scaleanchor="x", scaleratio=1)
    fig.update_layout(height=640, margin=dict(l=0, r=0, t=70, b=70), template="plotly_white", showlegend=False,
                      title=dict(text=tit0, x=0, xanchor="left", font=dict(size=14)), hovermode="closest",
                      annotations=notas0, updatemenus=_botoes(lang, 3200),
                      sliders=_regua(rotulos, "Passo " if pt else "Step ", lang))
    return fig, len(quadros)


# ---------------------------------------------------------------------------
# 2. A gêmea sendo montada, chute a chute
# ---------------------------------------------------------------------------
def fig_montagem_gemea(m, cidade, cor, lang="pt", top=10):
    """m: saída de motor.montagem_gemea para a cidade escolhida."""
    pt = lang == "pt"
    d = lambda x, k=1: _n(x, k, lang)  # noqa: E731
    datas, n_pre, real, passos, ctrl = m["datas"], m["n_pre"], m["real"], m["passos"], m["controles"]
    w_fim = passos[-1]["w"]
    ordem = np.argsort(-w_fim)
    idx_top = ordem[:top]
    resto = ordem[top:]
    nomes_bar = [ctrl[i] for i in idx_top] + [("outras " if pt else "other ") + str(len(resto))]

    def barras(w):
        return np.concatenate([w[idx_top], [w[resto].sum()]]) * 100

    fig = make_subplots(rows=1, cols=2, column_widths=[0.62, 0.38], horizontal_spacing=0.12,
                        subplot_titles=(f"{cidade} × " + ("gêmea" if pt else "twin"),
                                        "Receita da gêmea (pesos, %)" if pt else "Twin recipe (weights, %)"))
    fig.add_vrect(x0=datas[n_pre], x1=datas[-1], fillcolor=AZUL_CLARO, opacity=0.18, line_width=0,
                  annotation_text="TV no ar" if pt else "TV on air", annotation_position="top left", row=1, col=1)
    fig.add_trace(go.Scatter(x=datas, y=real, name=cidade, line=dict(color=cor, width=2)), row=1, col=1)
    p0 = passos[0]
    fig.add_trace(go.Scatter(x=datas, y=p0["sint"], name="gêmea" if pt else "twin",
                             line=dict(color=AZUL_ESCURO, width=2, dash="dot")), row=1, col=1)
    fig.add_trace(go.Bar(y=nomes_bar[::-1], x=barras(p0["w"])[::-1], orientation="h", marker_color=cor,
                         text=[d(v) + "%" for v in barras(p0["w"])[::-1]], textposition="outside",
                         cliponaxis=False), row=1, col=2)

    def titulo(p, i):
        if i == 0:
            t = (f"<b>Chute inicial:</b> receita igual para todas — {d(100 / len(ctrl))}% de cada uma das "
                 f"{len(ctrl)} cidades sem TV. Erro médio antes da TV: <b>{d(p['mape'])}%</b>" if pt else
                 f"<b>Initial guess:</b> equal recipe — {d(100 / len(ctrl))}% of each of the {len(ctrl)} non-TV "
                 f"cities. Mean error before TV: <b>{d(p['mape'])}%</b>")
        elif p["it"] == "final":
            t = (f"<b>Receita final</b> (a mesma que o app usa): {p['n_ativas']} cidades com peso. "
                 f"Erro médio antes da TV: <b>{d(p['mape'])}%</b>. Na faixa azul, a mesma receita vira o "
                 "\"mundo sem TV\"" if pt else
                 f"<b>Final recipe</b> (the one the app uses): {p['n_ativas']} cities with weight. Mean error "
                 f"before TV: <b>{d(p['mape'])}%</b>. In the blue band, the same recipe becomes the \"no-TV world\"")
        else:
            t = (f"<b>Ajuste nº {p['it']}:</b> sobe o peso de quem ajuda a imitar, desce o de quem atrapalha "
                 f"({p['n_ativas']} cidades ainda com peso). Erro médio antes da TV: <b>{d(p['mape'])}%</b>" if pt
                 else f"<b>Adjustment #{p['it']}:</b> raise the weight of cities that help, lower those that don't "
                 f"({p['n_ativas']} cities still weighted). Mean error before TV: <b>{d(p['mape'])}%</b>")
        return t

    rotulos = [("início" if pt else "start") if i == 0 else ("final" if p["it"] == "final" else str(p["it"]))
               for i, p in enumerate(passos)]
    fig.frames = [go.Frame(name=r_, traces=[1, 2],
                           data=[go.Scatter(y=p["sint"]),
                                 go.Bar(x=barras(p["w"])[::-1], text=[d(v) + "%" for v in barras(p["w"])[::-1]])],
                           layout=dict(title_text=titulo(p, i)))
                  for i, (r_, p) in enumerate(zip(rotulos, passos))]
    xmax = max(barras(p["w"]).max() for p in passos) * 1.25
    fig.update_xaxes(range=[0, xmax], row=1, col=2)
    fig.update_yaxes(title_text="contas por dia" if pt else "accounts per day", row=1, col=1)
    fig.update_layout(height=500, margin=dict(l=10, r=10, t=90, b=110), template="plotly_white", showlegend=False,
                      title=dict(text=titulo(p0, 0), x=0, xanchor="left", font=dict(size=13)), hovermode="closest",
                      updatemenus=_botoes(lang, 900, y=-0.17),
                      sliders=_regua(rotulos, ("Ajuste: " if pt else "Adjustment: "), lang, y=-0.15))
    return fig
