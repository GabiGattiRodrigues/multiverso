"""Textos das abas O case, Desenho do teste, Robustez e Laboratório (PT e EN).

Os números vêm do dicionário `c`, montado no app a partir dos resultados reais.
"""


def _d(x, casas=1, lang="pt"):
    s = f"{x:.{casas}f}"
    return s.replace(".", ",") if lang == "pt" else s


# ---------------------------------------------------------------------------
# O case
# ---------------------------------------------------------------------------
def txt_case(c, lang):
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
## O case

### O problema de negócio
O **Orbe** é um banco digital (fictício) que traz clientes principalmente por mídia digital, onde cada conta tem
rastro: clique, link, cupom. O time de marketing quer testar **TV aberta**, que alcança muita gente mas **não deixa
rastro**: ninguém clica num comercial. A diretoria fez três perguntas:

1. A TV traz **contas novas que não viriam de outro jeito**?
2. Quanto custa **cada conta extra**?
3. **Vale escalar** para o Brasil todo?

### Por que não dá para medir do jeito de sempre
- **Não tem clique:** não dá para atribuir conta por conta à TV.
- **Antes × depois engana:** se as contas subirem em maio, pode ser salário, sazonalidade, concorrente… não dá
  para separar o que foi da TV.
- **Teste A/B comum não funciona:** não dá para mostrar o comercial para uma pessoa e esconder do vizinho.
  Quem "recebe" a TV é a cidade inteira.

### A solução: um teste geográfico (GeoLift)
Ligar a TV em **poucas cidades** e comparar com o que essas cidades teriam feito **sem** a TV. Esse "sem TV"
não existe, então ele é construído: para cada cidade testada, montamos uma **cidade gêmea** misturando cidades
que não viram o comercial. A diferença entre a cidade real e a gêmea durante a campanha é o efeito da TV.

### Como foi feito
| Quando | O quê |
|---|---|
| jan–abr/2026 | Histórico de contas novas por dia em 40 cidades (sem TV em lugar nenhum) |
| antes de ligar a TV | **Desenho do teste:** ensaios com o histórico para escolher onde testar → **{c['cidades_txt']}** |
| 4 a 31/mai/2026 | **Campanha:** TV nas 3 cidades, R$ {c['invest_txt']} de investimento, ~{d(c['custo_pct'])}% da população coberta |
| depois | **Leitura:** cidades gêmeas, efeito, checagens de sorte e custo por conta |

### A resposta
- **A TV funciona:** **+{d(c['lift'])}%** de contas novas nas cidades testadas (~{c['incr_txt']} contas a mais em 4 semanas).
- **Não foi sorte:** se a TV não tivesse feito nada, a chance de um resultado assim seria de {d(c['p'] * 100)}%
  (p-valor de um teste de permutação; explicado na aba 🎯 Resultado).
- **Custo de cada conta extra (CAC incremental):** R$ {c['cac_txt']}, abaixo do alvo de R$ {c['cac_meta_txt']} → **recomendação: escalar**
  para praças parecidas, medindo de novo, e usar o resultado para calibrar o MMM.

### De onde vem este projeto
É um projeto de estudo: fiz para aprender GeoLift e controle sintético aplicando a um problema de negócio, medir se
inserções de TV trazem novos clientes. O cenário é fictício e **os dados são 100% sintéticos**, o que tem uma vantagem:
como fui eu que gerei os dados, **sei o efeito verdadeiro** (+{d(c['v_lift'])}%) e dá para conferir se o método acerta.

### Guia das abas
| Aba | O que tem |
|---|---|
| 🎯 Resultado | O efeito da TV, o gráfico real × gêmeas e a conferência com a verdade |
| 🗺️ Mapa | Onde estão as cidades testadas e quem forma a gêmea de cada uma |
| 🧭 Desenho do teste | Como as 3 cidades foram escolhidas, com os ensaios no passado |
| 🧬 As gêmeas | A receita de cada cidade gêmea |
| 🧮 A conta da gêmea | A matemática, com um exemplo pequeno feito à mão |
| 🔍 Robustez | Como sabemos que não foi sorte |
| 🧪 Laboratório | Você escolhe o efeito verdadeiro e vê o método acertar ou errar |
| 📊 Dados | Os dados usados |
| 📚 Como funciona | O método resumido, com as fórmulas |
"""
    return f"""
## The case

### The business problem
**Orbe** is a (fictional) digital bank that acquires customers mostly through digital media, where every account
leaves a trail: click, link, coupon. Marketing wants to test **broadcast TV**, which reaches lots of people but
**leaves no trail**: nobody clicks on a TV ad. Leadership asked three questions:

1. Does TV bring **new accounts that wouldn't have come otherwise**?
2. How much does **each extra account** cost?
3. Is it **worth scaling** nationwide?

### Why the usual measurement doesn't work
- **No clicks:** you can't attribute accounts one by one to TV.
- **Before × after is misleading:** if accounts rise in May, it could be paydays, seasonality, a competitor…
- **A regular A/B test doesn't work:** you can't show the ad to one person and hide it from the neighbor.
  The whole city "receives" TV.

### The solution: a geo test (GeoLift)
Turn TV on in **a few cities** and compare with what those cities would have done **without** TV. That "no TV"
world doesn't exist, so it's built: for each tested city, we make a **twin city** by blending cities that didn't
see the ad. The gap between the real city and its twin during the campaign is the TV effect.

### How it was done
| When | What |
|---|---|
| Jan–Apr 2026 | Daily new accounts in 40 cities (no TV anywhere) |
| before TV | **Test design:** rehearsals on history to choose where to test → **{c['cidades_txt']}** |
| May 4–31, 2026 | **Campaign:** TV in the 3 cities, R$ {c['invest_txt']} invested, ~{d(c['custo_pct'])}% of population covered |
| after | **Readout:** twin cities, effect, luck checks and cost per account |

### The answer
- **TV works:** **+{d(c['lift'])}%** new accounts in the tested cities (~{c['incr_txt']} extra accounts in 4 weeks).
- **It wasn't luck:** if TV had done nothing, the chance of a result like this would be {d(c['p'] * 100)}%
  (p-value of a permutation test; explained in the 🎯 Result tab).
- **Cost per extra account (incremental CAC):** R$ {c['cac_txt']}, below the R$ {c['cac_meta_txt']} target → **recommendation: scale**
  to similar markets, measuring again, and use the result to calibrate the MMM.

### Where this project comes from
It's a study project: I built it to learn GeoLift and synthetic control by applying them to a business problem,
measuring whether TV spots bring new customers. The setting is fictional and **the data is 100% synthetic**, which has an upside:
since I generated the data, **I know the true effect** (+{d(c['v_lift'])}%) and can check whether the method gets it right.

### Tab guide
| Tab | What's in it |
|---|---|
| 🎯 Result | The TV effect, the real × twins chart and the check against the truth |
| 🗺️ Map | Where the tested cities are and who makes up each twin |
| 🧭 Test design | How the 3 cities were chosen, with the rehearsals in the past |
| 🧬 The twins | Each twin city's recipe |
| 🧮 The twin's math | The math, with a small hand-worked example |
| 🔍 Robustness | How we know it wasn't luck |
| 🧪 Lab | You choose the true effect and watch the method get it right or wrong |
| 📊 Data | The data used |
| 📚 How it works | The method in short, with formulas |
"""


# ---------------------------------------------------------------------------
# Desenho do teste
# ---------------------------------------------------------------------------
def txt_desenho_intro(c, lang):
    if lang == "pt":
        return """
### Antes de ligar a TV: onde testar?

**Exemplo:** imagine que você quer ouvir um sussurro. Numa festa barulhenta você não ouve nada; numa biblioteca,
ouve tudo. Algumas cidades são "festas barulhentas": as contas sobem e descem sozinhas e o efeito da TV some no meio
do barulho. Queremos as cidades-biblioteca.

Essa escolha é feita **só com os dados do passado** (jan–abr), antes de gastar qualquer real com TV. E a
ferramenta para medir o "barulho" de cada cidade são os **ensaios no passado**.
"""
    return """
### Before turning TV on: where to test?

**Example:** imagine you want to hear a whisper. At a noisy party you hear nothing; in a library you hear it all.
Some cities are "noisy parties": accounts go up and down on their own and the TV effect gets lost in the noise.
We want library cities.

This choice is made **only with past data** (Jan–Apr), before spending a cent on TV. And the tool to measure each
city's "noise" is the **rehearsals in the past**.
"""


def txt_ensaios(c, lang):
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
#### O que são os ensaios no passado?

São **campanhas de mentira** feitas em cima do histórico, em semanas em que **a gente sabe que nada aconteceu**.

**Exemplo:** para saber se uma balança é boa, você coloca um peso que conhece (uma moeda de 10 g) e vê se ela
marca. Se ela não percebe a moeda, não adianta usá-la para pesar coisas pequenas. Aqui, a "moeda" é um efeito de
TV inventado, de tamanho conhecido, e a "balança" é o GeoLift.

**Passo a passo de um ensaio:**
1. Escolhemos uma data de início de mentira no histórico, por exemplo **{c['ens_ini']}**, e 28 dias de "campanha"
   ({c['ens_ini']} a {c['ens_fim']}). Nesses dias não teve TV nenhuma.
2. Nas cidades candidatas, **multiplicamos as contas desses 28 dias** por um efeito que nós escolhemos. Com +2,5%,
   um dia com 200 contas vira 205.
3. Rodamos o GeoLift inteiro, como se fosse a campanha de verdade: monta as gêmeas com os dias **antes** do início
   de mentira, compara e calcula o p-valor.
4. Anotamos: o GeoLift **percebeu** o efeito (p-valor ≤ 0,10)? Sim ou não. É o **mesmo teste** da leitura final
   (teste de permutação com H₀: "efeito zero", explicado na aba 🔍 Robustez), só que rodado na campanha de mentira.

Repetimos isso com **{c['n_janelas']} datas de início diferentes** (a cada 3 dias, de {c['ens_primeiro']} a
{c['ens_ultimo']}) e com vários tamanhos de efeito (0%, 2,5%, 5%… até 25%).

- Com **efeito 0%** (não colocamos nada), o certo é o GeoLift **não** perceber. Se ele "percebe", é um **alarme falso**.
- O **poder** para um efeito é a fração dos {c['n_janelas']} ensaios em que ele percebeu.
- O **MDE** (menor efeito detectável) é o menor efeito percebido em **pelo menos 80%** dos ensaios.

Veja abaixo os {c['n_janelas']} ensaios das cidades escolhidas. Mude o tamanho do efeito de mentira:
"""
    return f"""
#### What are the rehearsals in the past?

They're **fake campaigns** run on historical data, in weeks when **we know nothing happened**.

**Example:** to know if a scale is good, you put a known weight on it (a 10 g coin) and see if it registers. If it
can't feel the coin, it's no use for weighing small things. Here the "coin" is a made-up TV effect of known size,
and the "scale" is GeoLift.

**Step by step of one rehearsal:**
1. We pick a fake start date in the history, e.g. **{c['ens_ini']}**, and 28 days of "campaign"
   ({c['ens_ini']} to {c['ens_fim']}). There was no TV on those days.
2. In the candidate cities, we **multiply the accounts of those 28 days** by an effect we choose. With +2.5%,
   a day with 200 accounts becomes 205.
3. We run the whole GeoLift as if it were the real campaign: build the twins with the days **before** the fake
   start, compare and compute the p-value.
4. We write down: did GeoLift **notice** the effect (p-value ≤ 0.10)? Yes or no. It's the **same test** as the final
   readout (a permutation test with H₀: "zero effect", explained in the 🔍 Robustness tab), run on the fake campaign.

We repeat this with **{c['n_janelas']} different start dates** (every 3 days, from {c['ens_primeiro']} to
{c['ens_ultimo']}) and with several effect sizes (0%, 2.5%, 5%… up to 25%).

- With **0% effect** (we added nothing), the right answer is for GeoLift **not** to notice. If it does, that's a **false alarm**.
- The **power** for an effect is the share of the {c['n_janelas']} rehearsals in which it noticed.
- The **MDE** (minimum detectable effect) is the smallest effect noticed in **at least 80%** of rehearsals.

Below are the {c['n_janelas']} rehearsals of the chosen cities. Change the size of the fake effect:
"""


def txt_poder(c, lang):
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
#### A curva de poder: resumo de todos os ensaios

Cada ponto do gráfico é **um tamanho de efeito de mentira** (eixo horizontal) e mostra **em quantos dos
{c['n_janelas']} ensaios o GeoLift percebeu** (eixo vertical). Como ler:

- **Em 0%:** não colocamos efeito nenhum, então o ideal é **0%** (nenhum alarme falso). Aqui deu {d(c['fp'] * 100, 0)}%.
- **Em 2,5%:** o GeoLift percebeu em **{d(c['poder25'] * 100, 0)}%** dos ensaios, acima da linha de 80%.
  Por isso o **MDE é {d(c['mde'])}%**.
- **De 5% para cima:** percebeu em todos.

**De onde vem o "+10% esperado"?** É a hipótese de planejamento: antes do teste ninguém sabe o efeito da TV, então o
time usa uma estimativa (campanhas parecidas, benchmarks de mercado ou o MMM) para checar se o teste tem chance de
enxergá-lo. Como o esperado (~10%) é bem maior que o MDE, o teste tem folga. O efeito de verdade só aparece depois,
na leitura do teste.
"""
    return f"""
#### The power curve: a summary of all rehearsals

Each point is **one fake effect size** (horizontal axis) and shows **in how many of the {c['n_janelas']} rehearsals
GeoLift noticed it** (vertical axis). How to read it:

- **At 0%:** we added no effect, so the ideal is **0%** (no false alarms). Here it was {d(c['fp'] * 100, 0)}%.
- **At 2.5%:** GeoLift noticed in **{d(c['poder25'] * 100, 0)}%** of rehearsals, above the 80% line.
  That's why the **MDE is {d(c['mde'])}%**.
- **From 5% up:** it noticed every time.

**Where does the "expected +10%" come from?** It's the planning hypothesis: before the test nobody knows TV's effect,
so the team uses an estimate (similar campaigns, market benchmarks or the MMM) to check whether the test can see it.
Since the expected (~10%) is well above the MDE, the test has room to spare. The real effect only shows up later, in
the test readout.
"""


def txt_funil(c, lang):
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
#### Do Brasil todo até 3 cidades: o funil da escolha

Todas as etapas usam só o histórico. Cada linha do funil é um filtro:

1. **{c['n_cidades']} cidades avaliadas sozinhas.** Todas menos São Paulo e Rio, onde a TV é cara demais para um
   teste. Cada uma passa pelos ensaios e ganha um MDE próprio.
2. **{c['n_final']} finalistas.** As cidades mais "silenciosas" (menor MDE; no empate, menor erro nos ensaios).
3. **{c['n_grupos']} grupos de 3.** Todas as combinações de 3 finalistas **de regiões diferentes**. Se as 3 fossem do
   Sul, uma chuva forte no Sul estragaria o teste inteiro.
4. **{c['n_orc']} cabem no orçamento.** O preço da TV acompanha o tamanho da cidade, então o grupo pode cobrir no
   máximo {d(c['teto'], 0)}% da população das 40 cidades.
5. **{c['n_mde']} enxergam um efeito de {d(c['mde'])}%.** Ficam os grupos com o menor MDE possível.
6. **{c['n_fp']} sem nenhum alarme falso.** Entre esses, ficam os que nunca "perceberam" efeito nos ensaios com 0%.
7. **Escolhido: {c['cidades_txt']}**, cobrindo {d(c['custo_pct'])}% da população.

Juntar 3 cidades ajuda: o barulho de uma compensa o da outra. Por isso grupos chegam a MDEs menores que as cidades sozinhas.
"""
    return f"""
#### From all of Brazil to 3 cities: the selection funnel

Every step uses only historical data. Each funnel row is a filter:

1. **{c['n_cidades']} cities assessed alone.** All except São Paulo and Rio, where TV is too expensive for a test.
   Each goes through the rehearsals and gets its own MDE.
2. **{c['n_final']} finalists.** The "quietest" cities (lowest MDE; on ties, lowest rehearsal error).
3. **{c['n_grupos']} groups of 3.** Every combination of 3 finalists **from different regions**. If all 3 were in the
   South, a storm in the South would ruin the whole test.
4. **{c['n_orc']} fit the budget.** TV prices follow city size, so a group can cover at most
   {d(c['teto'], 0)}% of the 40 cities' population.
5. **{c['n_mde']} can see a {d(c['mde'])}% effect.** The groups with the lowest possible MDE remain.
6. **{c['n_fp']} with no false alarms.** Among those, the ones that never "noticed" an effect in the 0% rehearsals remain.
7. **Chosen: {c['cidades_txt']}**, covering {d(c['custo_pct'])}% of the population.

Pooling 3 cities helps: one city's noise offsets another's. That's why groups reach lower MDEs than single cities.
"""


def txt_comparar_grupos(lang):
    if lang == "pt":
        return ("**Por que esse grupo e não outro?** O gráfico compara a curva de poder do escolhido com dois "
                "concorrentes. O **2º colocado** também enxerga 2,5%, mas deu alarme falso em um ensaio (ponto acima de "
                "zero em 0%). O grupo com **MDE de 5%** só passa da linha de 80% a partir de 5%: ele deixaria passar "
                "um efeito pequeno.")
    return ("**Why this group and not another?** The chart compares the chosen group's power curve with two "
            "competitors. The **runner-up** also sees 2.5%, but raised a false alarm in one rehearsal (point above "
            "zero at 0%). The **5% MDE** group only crosses the 80% line from 5% on: it would miss a small effect.")


def txt_ranking(lang):
    if lang == "pt":
        return """
#### Ranking dos grupos

A tabela mostra os 15 melhores grupos, já na ordem da escolha. O que cada coluna quer dizer:

| Coluna | O que é | Melhor quando |
|---|---|---|
| **Custo** | % da população das 40 cidades que o grupo cobre (o preço da TV acompanha) | menor (e no máximo 12%) |
| **MDE** | menor efeito que o GeoLift percebe em pelo menos 80% dos ensaios | menor |
| **Alarmes falsos** | % dos ensaios com efeito 0% em que o GeoLift "viu" um efeito que não existia | menor (ideal 0%) |
| **Poder em 2,5%** | % dos ensaios em que um efeito de 2,5% foi percebido | maior |
| **Erro de imitação** | erro médio diário das gêmeas antes da TV (MAPE). Mostra se a gêmea copia bem | menor |

A ordem é: menor MDE → menos alarmes falsos → menor erro nos ensaios.
"""
    return """
#### Group ranking

The table shows the top 15 groups, already in selection order. What each column means:

| Column | What it is | Better when |
|---|---|---|
| **Cost** | % of the 40 cities' population the group covers (TV price follows it) | lower (and at most 12%) |
| **MDE** | smallest effect GeoLift notices in at least 80% of rehearsals | lower |
| **False alarms** | % of 0%-effect rehearsals in which GeoLift "saw" an effect that wasn't there | lower (ideally 0%) |
| **Power at 2.5%** | % of rehearsals in which a 2.5% effect was noticed | higher |
| **Imitation error** | the twins' mean daily error before TV (MAPE). Shows how well the twin copies | lower |

The order is: lowest MDE → fewest false alarms → lowest rehearsal error.
"""


# ---------------------------------------------------------------------------
# Robustez
# ---------------------------------------------------------------------------
def txt_rob_intro(lang):
    if lang == "pt":
        return """
### Foi sorte?

Mesmo sem TV nenhuma, uma cidade às vezes se descola da sua gêmea: um evento local, um feriado, puro acaso.
Então precisamos responder: **o descolamento que vimos é grande demais para ser acaso?** Fazemos duas checagens.
"""
    return """
### Was it luck?

Even with no TV at all, a city sometimes drifts away from its twin: a local event, a holiday, pure chance.
So we need to answer: **is the drift we saw too big to be chance?** We run two checks.
"""


def txt_fila(c, lang):
    d = lambda x, k=2: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
#### Checagem 1 · A fila de suspeitos (placebo no espaço)

**Exemplo:** num teste de remédio, um grupo toma o remédio e outro toma placebo (pílula de farinha). Se o remédio
funciona, quem tomou o remédio tem que melhorar **mais** do que todo mundo que tomou placebo.

Aqui, as **{c['n_rank'] - 1} cidades sem TV** fazem o papel de quem tomou placebo:
1. Fingimos que **cada uma** delas teve TV em maio.
2. Montamos uma gêmea para cada uma, do mesmo jeito que fizemos com as cidades testadas.
3. Medimos o **descolamento** de cada uma:
   - **antes da TV:** o tamanho típico da diferença diária entre a cidade e a gêmea. É o "barulho normal" dela.
   - **durante a campanha:** o mesmo tamanho típico, só nas 4 semanas de maio.
   - **descolamento = durante ÷ antes.** Perto de 1 = nada mudou. Bem acima de 1 = a cidade se descolou da gêmea.

**Resultado:** nosso grupo teve descolamento de **{d(c['razao_trat'])}**: em maio, a distância para a gêmea ficou
{d(c['razao_trat'], 1)} vezes maior que o normal. A cidade sem TV que mais se descolou foi **{c['top_placebo']}**,
com {d(c['razao_top'])}. Nosso grupo ficou em **{c['rank']}º lugar entre {c['n_rank']}**.

**O p-valor dessa checagem:** é um **teste de permutação entre cidades** (teste de posto, de Abadie, Diamond &
Hainmueller, 2010).
- **H₀:** a TV não fez nada → nosso grupo é só mais um na fila, e qualquer posição é igualmente provável.
- **Estatística:** o descolamento (durante ÷ antes).
- **Unicaudal:** só conta como evidência ficar **no topo** da fila (descolar mais que os placebos).
- **p-valor** = posição na fila ÷ tamanho da fila = {c['rank']}/{c['n_rank']} = **{d(c['p_esp'], 3)}**.
  Com {c['n_rank']} na fila, esse é o menor p possível — por isso este teste confirma, mas quem dá o p-valor
  principal e o intervalo é a checagem 2.
"""
    return f"""
#### Check 1 · The line-up of suspects (placebo in space)

**Example:** in a drug trial, one group takes the drug and another takes a placebo (a sugar pill). If the drug
works, those who took it must improve **more** than everyone who took the placebo.

Here, the **{c['n_rank'] - 1} cities without TV** play the placebo group:
1. We pretend **each one** of them had TV in May.
2. We build a twin for each, the same way we did for the tested cities.
3. We measure each one's **drift**:
   - **before TV:** the typical size of the daily gap between the city and its twin. That's its "normal noise".
   - **during the campaign:** the same typical size, only for the 4 weeks of May.
   - **drift = during ÷ before.** Close to 1 = nothing changed. Well above 1 = the city drifted away from its twin.

**Result:** our group had a drift of **{d(c['razao_trat'])}**: in May, the distance to its twin was
{d(c['razao_trat'], 1)} times bigger than normal. The non-TV city that drifted the most was **{c['top_placebo']}**,
with {d(c['razao_top'])}. Our group ranked **#{c['rank']} out of {c['n_rank']}**.

**This check's p-value:** it's a **permutation test across cities** (a rank test, from Abadie, Diamond &
Hainmueller, 2010).
- **H₀:** TV did nothing → our group is just another one in the line-up, and every position is equally likely.
- **Statistic:** the drift (during ÷ before).
- **One-sided:** only being **at the top** counts as evidence (drifting more than the placebos).
- **p-value** = position ÷ line-up size = {c['rank']}/{c['n_rank']} = **{d(c['p_esp'], 3)}**.
  With {c['n_rank']} in the line-up, that's the smallest possible p — so this test confirms, but the main p-value
  and the interval come from check 2.
"""


def txt_conforme(c, lang):
    d = lambda x, k=0: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
#### Checagem 2 · De que tamanho foi o efeito? (testando suspeitas)

A checagem 1 diz **se** a TV teve efeito. Esta diz **de que tamanho** ele pode ter sido.

**A ideia em uma frase:** a gente chuta um tamanho para o efeito da TV (a "suspeita"), **desconta** esse chute das
contas das 3 cidades durante a campanha e vê se o que sobra parece o **barulho normal** de antes da TV. Se parece,
a suspeita é plausível. Se não parece, a suspeita está errada.

**Exemplo:** um amigo diz que a academia fez ele emagrecer 5 kg. Antes da academia, o peso dele variava uns 0,5 kg
pra cima ou pra baixo de uma semana pra outra. Se a suspeita "a academia tirou 5 kg" estiver certa, então somando
de volta os 5 kg, o peso dele deveria ficar onde sempre esteve, variando só aqueles 0,5 kg. Se somando 5 kg ele fica
muito acima do normal, a academia tirou menos que 5 kg. Se fica muito abaixo, tirou mais.

**Com os números do teste** (o slider abaixo faz exatamente isso):
- Na campanha, as 3 cidades abriram **{c['hip0_real']} contas**.
- **Suspeita 0%** ("a TV não fez nada"): não desconta nada. As gêmeas previam {c['hip0_gemea']}, então sobram
  **{c['hip0_sobra']} contas** a mais em 28 dias. Barulho normal não chega nisso → p = {_d(c['hip0_p'], 3, lang)} → **descartada**.
- **Suspeita +{d(c['hipm_theta'])}%**: {c['hip0_real']} ÷ {_d(1 + c['hipm_theta'] / 100, 2, lang)} = {c['hipm_desc']} contas.
  As gêmeas previam {c['hipm_gemea']}: sobram **{c['hipm_sobra']}**, tamanho de barulho normal → p = {_d(c['hipm_p'], 3, lang)} → **plausível**.
- **Suspeita +{d(c['hipa_theta'])}%**: {c['hip0_real']} ÷ {_d(1 + c['hipa_theta'] / 100, 2, lang)} = {c['hipa_desc']} contas.
  As gêmeas previam {c['hipa_gemea']}: agora ficam **{c['hipa_sobra']}** (abaixo do normal) → p = {_d(c['hipa_p'], 3, lang)} → **descartada**.

*Por que aqui sobram {c['hip0_sobra']} e não as {c['incr_txt']} contas incrementais do Resultado?* Porque, para cada
suspeita, o teste **remonta as gêmeas usando também os dias de TV** (passo 2 abaixo). Na suspeita 0%, a gêmea
"enxerga" maio e puxa um pedaço do efeito para si, então a diferença encolhe. É um jeito **conservador** de testar:
mesmo assim a sobra é grande demais para ser acaso. Pelo mesmo motivo, as gêmeas mudam um pouco de uma suspeita para outra.

**O que o teste faz, passo a passo, para cada suspeita θ:**
1. **Desconta a suspeita:** divide as contas das 3 cidades nos 28 dias de TV por (1 + θ). Com θ = 9%, divide por 1,09.
2. **Remonta as gêmeas com os {c['T']} dias** (antes e durante a TV). Pode, porque, se a suspeita estiver certa, depois do
   desconto é como se ninguém tivesse visto TV.
3. **Calcula o erro de cada dia:** contas das cidades (já descontadas) − contas das gêmeas. São as **barras** do gráfico
   da esquerda.
4. **Soma os erros dos 28 dias de campanha.** Esse é o número que o teste julga.
5. **Roleta:** se a suspeita estiver certa, os 28 dias da campanha não têm nada de especial, então qualquer outro
   trecho de 28 dias deveria dar uma soma parecida. O teste gira a série de erros {c['T']} vezes (cada dia vira o começo
   uma vez) e, em cada giro, soma os 28 dias que caem na posição da campanha. É o gráfico da direita.
6. **p-valor** = fração dos {c['T']} giros em que a soma deu **tão grande ou maior** (em módulo) que a da campanha.
   p > 0,10 → a soma da campanha é normal → suspeita **plausível** ✅. p ≤ 0,10 → é estranha → suspeita **descartada** ❌.

**Como ler o gráfico de barras:** as barras **cinza** são os erros antes da TV, o barulho normal, sempre em volta de zero.
As barras **coloridas** são os erros da campanha depois de descontar a sua suspeita.
- Suspeita **baixa demais** → as barras coloridas ficam quase todas **acima** de zero (sobrou efeito sem explicar).
- Suspeita **alta demais** → ficam quase todas **abaixo** de zero (descontou efeito que não existia).
- Suspeita **plausível** → ficam espalhadas em volta de zero, como as cinza (e ficam azuis; laranja = descartada).

Teste você mesma: mexa no slider.
"""
    return f"""
#### Check 2 · How big was the effect? (testing suspicions)

Check 1 says **whether** TV had an effect. This one says **how big** it could have been.

**The idea in one sentence:** we guess a size for the TV effect (the "suspicion"), **remove** that guess from the 3
cities' accounts during the campaign and see whether what's left looks like the **normal noise** from before TV. If it
does, the suspicion is plausible. If it doesn't, the suspicion is wrong.

**Example:** a friend says the gym made him lose 5 kg. Before the gym, his weight moved about 0.5 kg up or down from
week to week. If "the gym took off 5 kg" is right, then adding the 5 kg back, his weight should sit where it always
did, moving only those 0.5 kg. If adding 5 kg puts him way above normal, the gym took off less than 5 kg. If way
below, it took off more.

**With the test's numbers** (the slider below does exactly this):
- During the campaign, the 3 cities opened **{c['hip0_real']} accounts**.
- **Suspicion 0%** ("TV did nothing"): nothing removed. The twins predicted {c['hip0_gemea']}, so **{c['hip0_sobra']}
  extra accounts** are left over 28 days. Normal noise doesn't get there → p = {c['hip0_p']:.3f} → **ruled out**.
- **Suspicion +{c['hipm_theta']:.0f}%**: {c['hip0_real']} ÷ {1 + c['hipm_theta'] / 100:.2f} = {c['hipm_desc']} accounts.
  The twins predicted {c['hipm_gemea']}: **{c['hipm_sobra']}** left, normal-noise size → p = {c['hipm_p']:.3f} → **plausible**.
- **Suspicion +{c['hipa_theta']:.0f}%**: {c['hip0_real']} ÷ {1 + c['hipa_theta'] / 100:.2f} = {c['hipa_desc']} accounts.
  The twins predicted {c['hipa_gemea']}: now **{c['hipa_sobra']}** (below normal) → p = {c['hipa_p']:.3f} → **ruled out**.

*Why is the leftover {c['hip0_sobra']} here and not the {c['incr_txt']} incremental accounts from Result?* Because, for each
suspicion, the test **rebuilds the twins using the TV days too** (step 2 below). Under the 0% suspicion, the twin
"sees" May and absorbs part of the effect, so the gap shrinks. It's a **conservative** way to test: even so, the
leftover is too big to be chance. For the same reason, the twins change slightly from one suspicion to another.

**What the test does, step by step, for each suspicion θ:**
1. **Remove the suspicion:** divide the 3 cities' accounts in the 28 TV days by (1 + θ). With θ = 9%, divide by 1.09.
2. **Rebuild the twins using all {c['T']} days** (before and during TV). That's allowed because, if the suspicion is
   right, after removing it it's as if nobody saw TV.
3. **Compute each day's error:** cities' accounts (after removal) − twins' accounts. These are the **bars** on the left.
4. **Add up the errors of the 28 campaign days.** That's the number the test judges.
5. **Roulette:** if the suspicion is right, the 28 campaign days are nothing special, so any other 28-day stretch should
   give a similar sum. The test rotates the error series {c['T']} times (each day becomes the start once) and, in each
   rotation, adds up the 28 days that land in the campaign's position. That's the chart on the right.
6. **p-value** = share of the {c['T']} rotations whose sum is **as large or larger** (in absolute value) than the
   campaign's. p > 0.10 → the campaign sum is normal → **plausible** ✅. p ≤ 0.10 → it's strange → **ruled out** ❌.

**Reading the bar chart:** **gray** bars are the errors before TV — normal noise, always around zero. **Colored** bars
are the campaign errors after removing your suspicion.
- Suspicion **too low** → the colored bars sit mostly **above** zero (unexplained effect left over).
- Suspicion **too high** → they sit mostly **below** zero (you removed an effect that wasn't there).
- **Plausible** suspicion → they scatter around zero like the gray ones (and turn blue; orange = ruled out).

Try it: move the slider.
"""


def txt_conforme_resultado(theta, h, lang):
    """h: saída de motor.residuos_hipotese."""
    plaus = h["p"] > 0.10
    T, n = h["T"], h["n_giros_extremos"]
    br = lambda x: f"{x:,.0f}".replace(",", ".")  # noqa: E731
    sobra = h["real_descontado"] - h["gemea"]
    if lang == "pt":
        sinal = ("+" if theta > 0 else "") + _d(theta, 0)
        sobra_txt = f"{sobra:+,.0f}".replace(",", ".")
        return (f"**Sua suspeita: {sinal}%.** As 3 cidades abriram {br(h['real_bruto'])} contas na campanha; descontando "
                f"{sinal}% sobram **{br(h['real_descontado'])}**. As gêmeas previam **{br(h['gemea'])}**. Diferença em 28 dias: "
                f"**{sobra_txt} contas**. "
                f"Na roleta, **{n} dos {T} giros** deram uma soma tão grande quanto essa (em módulo) → "
                f"p-valor = {n}/{T} = **{_d(h['p'], 3)}** → "
                + ("✅ **plausível**: descontando esse efeito, o que sobra é barulho normal."
                   if plaus else "❌ **descartada**: mesmo descontando esse efeito, sobra uma diferença grande demais "
                                 "para ser barulho."))
    return (f"**Your suspicion: {theta:+.0f}%.** The 3 cities opened {h['real_bruto']:,.0f} accounts during the campaign; "
            f"removing {theta:+.0f}% leaves **{h['real_descontado']:,.0f}**. The twins predicted **{h['gemea']:,.0f}**. "
            f"Gap over 28 days: **{sobra:+,.0f} accounts**. In the roulette, **{n} of the {T} rotations** gave a sum this "
            f"large (in absolute value) → p-value = {n}/{T} = **{h['p']:.3f}** → "
            + ("✅ **plausible**: after removing this effect, what's left is normal noise."
               if plaus else "❌ **ruled out**: even after removing this effect, the gap is too big to be noise."))


def txt_curva_p(c, lang):
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
**Fazendo isso para todas as suspeitas de −30% a +50%**, de meio em meio ponto, sai o gráfico abaixo. Cada ponto da
curva é uma suspeita e seu p-valor (um teste separado para cada uma, com H₀: "o efeito foi exatamente essa suspeita").
Juntar as suspeitas que **não** foram descartadas é o jeito de transformar um teste num intervalo (*inverter o teste*):
- **Acima da linha tracejada (10%)** = plausível. A faixa azul junta todas as plausíveis: é o **intervalo de 90%**,
  de **{d(c['ic_lo'])}% a {d(c['ic_hi'])}%**.
- **Efeito zero** tem p-valor de **{d(c['p'], 3)}**: muito improvável que a TV não tenha feito nada.
- A linha laranja é a **verdade** (+{d(c['v_lift'])}%), que só conhecemos porque os dados são sintéticos. Ela cai dentro da faixa.
"""
    return f"""
**Doing this for every suspicion from −30% to +50%**, in half-point steps, gives the chart below. Each point on the
curve is one suspicion and its p-value (a separate test for each, with H₀: "the effect was exactly this suspicion").
Collecting the suspicions that were **not** ruled out turns a test into an interval (*inverting the test*):
- **Above the dashed line (10%)** = plausible. The blue band gathers all plausible ones: it's the **90% interval**,
  from **{c['ic_lo']:.1f}% to {c['ic_hi']:.1f}%**.
- **Zero effect** has a p-value of **{c['p']:.3f}**: it's very unlikely that TV did nothing.
- The orange line is the **truth** (+{c['v_lift']:.1f}%), known only because the data is synthetic. It falls inside the band.
"""


# ---------------------------------------------------------------------------
# Laboratório
# ---------------------------------------------------------------------------
def txt_lab_intro(c, lang):
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
### Laboratório: aqui você manda na verdade

No mundo real, nunca sabemos o efeito verdadeiro da TV. Aqui sabemos, porque os dados são sintéticos. O
laboratório usa isso para mostrar **quando o método acerta e quando ele pode errar**.

**O que acontece quando você mexe nos controles:**
1. Você escolhe o **efeito verdadeiro** da TV (o quanto ela "realmente" funcionou).
2. O app refaz as contas das 3 cidades testadas nas 4 semanas de TV com esse efeito. O resto dos dados fica igual.
3. Ele sorteia o **acaso do dia a dia** (gente que abre conta num dia e não no outro). A **semente** é o número
   desse sorteio: mesma semente = mesmo acaso; outra semente = mesmo efeito, outro acaso.
4. O GeoLift roda **do zero, sem saber a verdade**: monta as gêmeas, mede o efeito, calcula intervalo e p-valor.
5. O app compara o que o GeoLift disse com a verdade que você escolheu.

**Como ler os números:**
- **Verdade:** o efeito que você escolheu, já considerando que a TV demora uns dias para "pegar".
- **GeoLift:** o efeito que o método estimou. Embaixo, a diferença para a verdade, em pontos percentuais.
- **Intervalo de 90%:** a faixa de efeitos plausíveis. O ideal é a verdade cair dentro.
- **p-valor:** do teste de permutação com H₀: "a TV teve efeito zero" (o mesmo do Resultado). Abaixo de 0,10, o
  GeoLift diz "teve efeito"; acima, diz "não dá para afirmar".

**Experimentos para fazer:**
- **0%:** a TV não fez nada. O certo é p-valor alto e o intervalo passando pelo zero.
- **2%:** um efeito pequeno. Troque a semente algumas vezes: o GeoLift não consegue afirmar que teve efeito, mas
  o intervalo continua contendo a verdade.
- **5%:** perto do limite. Troque a semente: às vezes ele confirma, às vezes não.
- **10%:** parecido com o caso real.
- **−3%:** a TV atrapalhou (raro, mas possível). O método também precisa enxergar efeito negativo.
"""
    return f"""
### Lab: here you control the truth

In the real world, we never know TV's true effect. Here we do, because the data is synthetic. The lab uses that to
show **when the method gets it right and when it can get it wrong**.

**What happens when you move the controls:**
1. You choose TV's **true effect** (how much it "really" worked).
2. The app rebuilds the 3 tested cities' accounts in the 4 TV weeks with that effect. The rest of the data stays the same.
3. It draws the **day-to-day chance** (people opening accounts one day and not the next). The **seed** is the number
   of that draw: same seed = same chance; another seed = same effect, different chance.
4. GeoLift runs **from scratch, without knowing the truth**: builds the twins, measures the effect, computes interval and p-value.
5. The app compares what GeoLift said with the truth you chose.

**How to read the numbers:**
- **Truth:** the effect you chose, already accounting for TV taking a few days to "kick in".
- **GeoLift:** the effect the method estimated. Below it, the gap to the truth in percentage points.
- **90% interval:** the range of plausible effects. Ideally the truth falls inside.
- **p-value:** from the permutation test with H₀: "TV had zero effect" (same as in Result). Below 0.10, GeoLift
  says "there was an effect"; above, it says "can't tell".

**Experiments to try:**
- **0%:** TV did nothing. The right answer is a high p-value and an interval crossing zero.
- **2%:** a small effect. Change the seed a few times: GeoLift can't confirm an effect, but the interval still
  contains the truth.
- **5%:** near the limit. Change the seed: sometimes it confirms, sometimes not.
- **10%:** close to the real case.
- **−3%:** TV hurt (rare, but possible). The method must also see negative effects.
"""


def txt_lab_veredito(verd, est, lo, hi, p, lang):
    dentro = lo <= verd <= hi
    detectou = p <= 0.10
    if lang == "pt":
        a = "✅ A verdade está **dentro** do intervalo." if dentro else "❌ A verdade ficou **fora** do intervalo."
        if abs(verd) < 0.5:
            b = ("✅ O GeoLift **não viu efeito**, como devia." if not detectou else
                 "⚠️ O GeoLift viu um efeito que **não existe** (alarme falso). Acontece em ~10% das vezes com p ≤ 0,10.")
        else:
            b = ("✅ O GeoLift **detectou** o efeito." if detectou else
                 "⚠️ O GeoLift **não conseguiu afirmar** que teve efeito: ele é pequeno demais para este teste, ou o acaso atrapalhou.")
        return a + " " + b
    a = "✅ The truth is **inside** the interval." if dentro else "❌ The truth fell **outside** the interval."
    if abs(verd) < 0.5:
        b = ("✅ GeoLift **saw no effect**, as it should." if not detectou else
             "⚠️ GeoLift saw an effect that **doesn't exist** (false alarm). It happens ~10% of the time with p ≤ 0.10.")
    else:
        b = ("✅ GeoLift **detected** the effect." if detectou else
             "⚠️ GeoLift **couldn't confirm** an effect: it's too small for this test, or chance got in the way.")
    return a + " " + b


def txt_lab_exemplo(e, lang):
    """e: dict com os números do cenário de 10% (semente 7)."""
    d = lambda x, k=1: _d(x, k, lang)  # noqa: E731
    if lang == "pt":
        return f"""
#### Exemplo guiado: a TV deu +10%

1. **Você escolhe +10%.** Isso quer dizer que, depois de "pegar", a TV aumenta as contas das 3 cidades em 10%.
2. **Por que a verdade aparece como +{d(e['verd'])}% e não +10%?** Porque a TV demora uns dias para fazer efeito:
   na primeira semana o efeito ainda está subindo (2%, 4%, 6%…) e só depois chega aos 10%. A média das 4 semanas
   fica em **+{d(e['verd'])}%**. Esse é o número que o GeoLift precisa acertar.
3. **O GeoLift roda sem saber de nada** e estima **+{d(e['est'])}%**. Errou por {d(e['est'] - e['verd'])} ponto percentual.
4. **O intervalo de 90%** vai de **{d(e['lo'])}% a {d(e['hi'])}%**. A verdade (+{d(e['verd'])}%) está dentro ✅.
5. **O p-valor** é **{d(e['p'], 3)}**, abaixo de 0,10: o GeoLift afirma que teve efeito ✅.

**Conclusão do exemplo:** com um efeito desse tamanho, o método acerta a direção, chega perto do tamanho e o
intervalo contém a verdade.

#### O mesmo teste com outros efeitos

A tabela abaixo roda o laboratório para vários efeitos verdadeiros (todos com a semente 7):
"""
    return f"""
#### Guided example: TV gave +10%

1. **You choose +10%.** That means that, once it "kicks in", TV increases the 3 cities' accounts by 10%.
2. **Why does the truth show +{e['verd']:.1f}% and not +10%?** Because TV takes a few days to work: in the first week
   the effect is still ramping up (2%, 4%, 6%…) and only then reaches 10%. The 4-week average is **+{e['verd']:.1f}%**.
   That's the number GeoLift has to hit.
3. **GeoLift runs knowing nothing** and estimates **+{e['est']:.1f}%**. It missed by {e['est'] - e['verd']:.1f} percentage point.
4. **The 90% interval** goes from **{e['lo']:.1f}% to {e['hi']:.1f}%**. The truth (+{e['verd']:.1f}%) is inside ✅.
5. **The p-value** is **{e['p']:.3f}**, below 0.10: GeoLift says there was an effect ✅.

**Takeaway:** with an effect this size, the method gets the direction right, gets close on the size, and the
interval contains the truth.

#### The same test with other effects

The table below runs the lab for several true effects (all with seed 7):
"""


def txt_lab_leitura(lang):
    if lang == "pt":
        return """
**O que a tabela ensina:**
- **0%:** o GeoLift não vê efeito, como devia. Nada de alarme falso.
- **2% e −3%:** efeitos pequenos se escondem no barulho do dia a dia. O GeoLift **não consegue afirmar** nada, mas
  o intervalo ainda contém a verdade. "Não consegui ver" é diferente de "não teve efeito".
- **A partir de ~5%:** o efeito começa a aparecer com p-valor abaixo de 0,10.
- **10% e 15%:** detecta com folga, e o intervalo contém a verdade.
- **Os palpites ficam ~1 ponto acima da verdade em todos os casos.** Não é azar repetido: a semente só muda o acaso
  das 3 cidades testadas, e as gêmeas são as mesmas em todas as linhas. Nesse maio específico, as gêmeas ficaram
  ~1 ponto abaixo do que deveriam, e esse erro aparece em todos os cenários. Por isso o intervalo existe.

**Uma lição honesta:** no Desenho do teste, os ensaios estimaram um MDE de 2,5%. Aqui, na prática, efeitos de até
~4% passam sem ser confirmados. Os ensaios usam só 12 janelas do passado, então o MDE é uma estimativa e tende a ser
otimista. Na vida real, vale planejar com folga: a TV deveria trazer algo perto de +10%, então o teste continuava
seguro, mas um efeito de 3% passaria batido.
"""
    return """
**What the table teaches:**
- **0%:** GeoLift sees no effect, as it should. No false alarm.
- **2% and −3%:** small effects hide in the day-to-day noise. GeoLift **can't confirm** anything, but the interval
  still contains the truth. "I couldn't see it" is not the same as "there was no effect".
- **From ~5% up:** the effect starts showing with a p-value below 0.10.
- **10% and 15%:** detected with room to spare, and the interval contains the truth.
- **Estimates land ~1 point above the truth in every case.** It's not repeated bad luck: the seed only changes the
  chance in the 3 tested cities, and the twins are the same in every row. In this particular May, the twins came out
  ~1 point below where they should be, and that error shows up in every scenario. That's why the interval exists.

**An honest lesson:** in Test design, the rehearsals estimated a 2.5% MDE. Here, in practice, effects up to ~4% go
unconfirmed. The rehearsals use only 12 past windows, so the MDE is an estimate and tends to be optimistic. In real
life, plan with slack: TV was expected to bring around +10%, so the test was still safe, but a 3% effect would slip by.
"""


# ---------------------------------------------------------------------------
# Resultado: o que é CAC e qual teste o p-valor faz
# ---------------------------------------------------------------------------
def txt_cac(c, lang):
    if lang == "pt":
        abaixo = c["cac"] <= c["cac_meta"]
        return f"""
#### 💰 O que é CAC (e por que "incremental")

**CAC = Custo de Aquisição de Cliente.** É quanto a empresa gasta, em média, para trazer **um cliente novo**:

$$\\text{{CAC}} = \\frac{{\\text{{quanto foi investido}}}}{{\\text{{clientes novos que esse investimento trouxe}}}}$$

**Exemplo:** você gasta R\\$ 100 em panfletos e 4 pessoas aparecem **por causa** deles → CAC = R\\$ 100 ÷ 4 = R\\$ 25
por cliente.

**O pulo do gato é o "incremental".** Durante a campanha, as 3 cidades abriram **{c['real_tv_txt']} contas**. Mas a
maioria viria de qualquer jeito (mídia digital, indicação, boca a boca): as gêmeas mostram que, sem TV, teriam sido
**~{c['gemea_tv_txt']}**. Só **~{c['incr_txt']}** existem **por causa da TV**. Por isso:
- ❌ **CAC ingênuo:** R\\$ {c['invest_txt']} ÷ {c['real_tv_txt']} contas = **R\\$ {c['cac_ingenuo_txt']}**. Parece baratíssimo,
  mas dá à TV o crédito de contas que ela não trouxe.
- ✅ **CAC incremental:** R\\$ {c['invest_txt']} ÷ {c['incr_txt']} contas = **R\\$ {c['cac_txt']}** por conta extra. É o preço
  real de cada conta que a TV trouxe.

**E o CAC-alvo?** É o máximo que o banco aceita pagar por um cliente novo (na barra lateral: R\\$ {c['cac_meta_txt']}).
Normalmente sai de quanto um cliente rende ao longo do tempo (o LTV) e de quanto custam os clientes dos outros canais.
Aqui o CAC incremental ficou **{"abaixo" if abaixo else "acima"}** do alvo, então a TV
**{"se paga" if abaixo else "não se paga"}** na régua do banco. Mude o investimento ou o alvo na barra lateral e veja a
recomendação mudar.
"""
    abaixo = c["cac"] <= c["cac_meta"]
    return f"""
#### 💰 What is CAC (and why "incremental")

**CAC = Customer Acquisition Cost.** It's how much the company spends, on average, to bring in **one new customer**:

$$\\text{{CAC}} = \\frac{{\\text{{amount invested}}}}{{\\text{{new customers that investment brought}}}}$$

**Example:** you spend R\\$ 100 on flyers and 4 people show up **because of** them → CAC = R\\$ 100 ÷ 4 = R\\$ 25 per
customer.

**The trick is "incremental".** During the campaign, the 3 cities opened **{c['real_tv_txt']} accounts**. But most
would have come anyway (digital media, referrals, word of mouth): the twins show that without TV it would have been
**~{c['gemea_tv_txt']}**. Only **~{c['incr_txt']}** exist **because of TV**. So:
- ❌ **Naive CAC:** R\\$ {c['invest_txt']} ÷ {c['real_tv_txt']} accounts = **R\\$ {c['cac_ingenuo_txt']}**. Looks super cheap,
  but credits TV with accounts it didn't bring.
- ✅ **Incremental CAC:** R\\$ {c['invest_txt']} ÷ {c['incr_txt']} accounts = **R\\$ {c['cac_txt']}** per extra account. That's
  the real price of each account TV brought.

**And the target CAC?** It's the most the bank is willing to pay for a new customer (sidebar: R\\$ {c['cac_meta_txt']}).
It usually comes from how much a customer is worth over time (LTV) and what customers from other channels cost.
Here the incremental CAC came out **{"below" if abaixo else "above"}** the target, so TV **{"pays off" if abaixo else
"doesn't pay off"}** by the bank's yardstick. Change the investment or the target in the sidebar and watch the
recommendation change.
"""


def txt_pvalor(c, lang):
    if lang == "pt":
        return f"""
#### 🧪 Qual teste o p-valor está fazendo?

O p-valor de **{_d(c['p'], 3)}** vem de um **teste de permutação** (a *inferência conforme* de Chernozhukov, Wüthrich & Zhu,
2021 — a mesma família que o GeoLift da Meta usa). **Não é** um teste t nem um teste z: ele não supõe que os erros
seguem uma curva normal; ele monta o "mundo do acaso" com os próprios dados.

| Peça do teste | No Multiverso |
|---|---|
| **Hipótese nula (H₀)** | a TV teve efeito **zero** nas 3 cidades |
| **Hipótese alternativa (H₁)** | a TV teve **algum** efeito, para mais ou para menos (teste **bicaudal**) |
| **O que o teste mede** | a soma dos erros diários (cidades reais − gêmeas) nos 28 dias de TV, em módulo |
| **O "mundo do acaso"** | se H₀ for verdade, nenhum dos {c['T']} dias é especial. Então o teste gira a série de erros {c['T']} vezes e soma, em cada giro, os 28 dias que caem no lugar da campanha |
| **p-valor** | fração dos giros com soma tão grande quanto a da campanha: {c['n_giros']}/{c['T']} = **{_d(c['p'], 3)}** |
| **Regra de decisão** | p ≤ 0,10 → rejeita H₀ ("teve efeito"). Nível de 10%, o padrão do GeoLift, que casa com o intervalo de 90% |

**Traduzindo:** se a TV não tivesse feito nada, só **{c['n_giros']} em cada {c['T']}** trechos de 28 dias teriam um descolamento
desse tamanho. É raro demais para ser acaso. Um detalhe: com {c['T']} giros, o menor p-valor possível é
1/{c['T']} ≈ {_d(1 / c['T'], 3)}.

A conta inteira, com gráficos e um slider para testar outras hipóteses, está na aba 🔍 **Robustez** (checagem 2).
"""
    return f"""
#### 🧪 Which test is the p-value running?

The **{c['p']:.3f}** p-value comes from a **permutation test** (the *conformal inference* of Chernozhukov, Wüthrich &
Zhu, 2021 — the same family Meta's GeoLift uses). It is **not** a t-test or a z-test: it doesn't assume errors follow a
normal curve; it builds the "world of chance" from the data itself.

| Test piece | In Multiverso |
|---|---|
| **Null hypothesis (H₀)** | TV had **zero** effect in the 3 cities |
| **Alternative (H₁)** | TV had **some** effect, up or down (**two-sided** test) |
| **What it measures** | the sum of daily errors (real cities − twins) over the 28 TV days, in absolute value |
| **The "world of chance"** | if H₀ is true, none of the {c['T']} days is special. So the test rotates the error series {c['T']} times and, in each rotation, adds up the 28 days that land where the campaign is |
| **p-value** | share of rotations with a sum as large as the campaign's: {c['n_giros']}/{c['T']} = **{c['p']:.3f}** |
| **Decision rule** | p ≤ 0.10 → reject H₀ ("there was an effect"). 10% level, GeoLift's default, matching the 90% interval |

**In plain words:** if TV had done nothing, only **{c['n_giros']} in every {c['T']}** 28-day stretches would drift this much.
Too rare to be chance. One detail: with {c['T']} rotations, the smallest possible p-value is 1/{c['T']} ≈ {1 / c['T']:.3f}.

The full calculation, with charts and a slider to test other hypotheses, is in the 🔍 **Robustness** tab (check 2).
"""


# ---------------------------------------------------------------------------
# Simulações animadas
# ---------------------------------------------------------------------------
def txt_sim_escolha(lang):
    if lang == "pt":
        return """
#### ▶️ Simulação: do Brasil às 3 cidades (e às gêmeas)

Aperte **▶️ Play** e veja, no mapa, o caminho inteiro da escolha. Dá também para arrastar a régua de **Passos** e
ir no seu ritmo (passe o mouse nas cidades para ver os números). O que cada passo mostra:

1. **Ponto de partida:** 40 cidades com o histórico de contas de jan a abr, antes de qualquer TV.
2. **São Paulo e Rio saem do sorteio** (TV cara demais), mas seguem disponíveis para formar gêmeas.
3. **Ensaios com cada cidade sozinha:** a cor mostra o MDE de cada uma. Verde = "biblioteca" (enxerga efeitos
   pequenos); vermelho = "festa barulhenta".
4. **As 14 mais silenciosas viram finalistas.**
5. **Montando grupos de 3 finalistas** e vendo quem cai em cada filtro: duas cidades da mesma região, caro demais,
   MDE alto, alarme falso nos ensaios.
6. **O grupo que passa em tudo é o escolhido**, e cada cidade dele ganha uma cor.
7. **As gêmeas:** as cidades sem TV que formam a gêmea de cada escolhida, na mesma cor. Quanto maior a bolinha,
   mais ela pesa na receita.
"""
    return """
#### ▶️ Simulation: from all of Brazil to 3 cities (and their twins)

Press **▶️ Play** and watch the whole selection path on the map. You can also drag the **Step** ruler and go at your
own pace (hover over cities to see the numbers). What each step shows:

1. **Starting point:** 40 cities with Jan–Apr account history, before any TV.
2. **São Paulo and Rio leave the draw** (TV too expensive), but remain available to build twins.
3. **Rehearsals with each city alone:** color shows each city's MDE. Green = "library" (sees small effects);
   red = "noisy party".
4. **The 14 quietest become finalists.**
5. **Building groups of 3 finalists** and seeing who fails each filter: two cities in the same region, too
   expensive, high MDE, false alarm in rehearsals.
6. **The group that passes everything is chosen**, and each of its cities gets a color.
7. **The twins:** the non-TV cities that make up each chosen city's twin, in the same color. The bigger the dot,
   the more it weighs in the recipe.
"""


def txt_sim_gemea(c, lang):
    cd = c["cidade_sel"]
    if lang == "pt":
        return f"""
#### ▶️ Simulação: a gêmea de {cd} sendo montada

Aperte **▶️ Play** e veja o algoritmo procurar a receita:
- **Começo:** ele não sabe nada, então chuta uma receita **igual para todas** — um pouquinho de cada uma das cidades
  sem TV. A gêmea sai "achatada": é a média do Brasil, não o jeito de {cd}.
- **A cada ajuste:** ele olha os dias **antes da TV**, vê onde a gêmea errou e **sobe o peso** das cidades que ajudam a
  imitar {cd} e **desce o peso** das que atrapalham (sem deixar nenhum peso negativo e sempre somando 100%). Repare o
  erro médio caindo no título e várias cidades saindo da receita (peso zero).
- **Final:** a receita que o app usa. Na faixa azul (TV no ar) a receita não muda mais: é ali que a gêmea vira o
  "mundo sem TV" e o espaço entre as duas linhas é o efeito da TV.

**Por que o erro cai "só" de {_d(c['mape_ini'], 1)}% para {_d(c['mape_fim'], 1)}%?** Porque o chute inicial já acerta
muita coisa: todas as cidades têm segunda forte, domingo fraco, pico no dia do salário e buraco no Carnaval. O que o
ajuste aprende é o **jeito próprio** de {cd} (a tendência e as ondas da região dela). Parece pouco, mas é justamente
esse pedaço que separa um efeito de TV de uma onda regional. O que sobra de erro é o sobe-e-desce aleatório do dia a
dia, que nenhuma receita consegue copiar, e por isso o efeito é lido na soma dos 28 dias.
"""
    return f"""
#### ▶️ Simulation: {cd}'s twin being built

Press **▶️ Play** and watch the algorithm search for the recipe:
- **Start:** it knows nothing, so it guesses an **equal recipe** — a little of each non-TV city. The twin comes out
  "flat": it's Brazil's average, not {cd}'s rhythm.
- **Each adjustment:** it looks at the days **before TV**, sees where the twin missed, and **raises the weight** of
  cities that help imitate {cd} and **lowers** those that don't (no negative weights, always summing to 100%). Watch
  the mean error drop in the title and several cities leave the recipe (zero weight).
- **Final:** the recipe the app uses. In the blue band (TV on air) the recipe no longer changes: that's where the twin
  becomes the "no-TV world" and the gap between the two lines is the TV effect.

**Why does the error drop "only" from {c['mape_ini']:.1f}% to {c['mape_fim']:.1f}%?** Because the initial guess already
gets a lot right: every city has strong Mondays, weak Sundays, payday spikes and the Carnival dip. What the adjustment
learns is {cd}'s **own rhythm** (its trend and regional waves). It looks small, but that's exactly the piece that
separates a TV effect from a regional wave. The remaining error is random day-to-day noise no recipe can copy, which
is why the effect is read over the 28-day sum.
"""


def txt_conversa(lang="pt"):
    """Como o Multiverso se liga aos outros projetos de mídia do portfólio."""
    if lang == "pt":
        return """
#### 🔗 Como este projeto conversa com os outros

Cada projeto responde uma parte da mesma pergunta: **onde pôr a verba de mídia?**

1. [**Dashboard Inteligente**](https://dashboardinteligente.streamlit.app/) mostra o que mudou e em qual campanha.
2. [**Ícaro**](https://icarocurvahill.streamlit.app/) divide a verba do mês entre as campanhas.
3. **Multiverso** (você está aqui) testa em algumas cidades e mede quanto a mídia trouxe de verdade.
4. [**Prisma**](https://prisma-mmm.streamlit.app/), o MMM, junta todas as mídias. O lift medido aqui ajuda a calibrar o modelo.

Com o efeito real em mãos, a verba é dividida de novo: na calculadora do Ícaro dá para informar quanto de cada mídia é
incremental. Os projetos usam bases sintéticas diferentes, então a ligação é de método, não de números.
"""
    return """
#### 🔗 How this project connects to the others

Each project answers part of the same question: **where should the media budget go?**

1. [**Smart Dashboard**](https://dashboardinteligente.streamlit.app/?lang=en) shows what changed and in which campaign.
2. [**Ícaro**](https://icarocurvahill.streamlit.app/?lang=en) splits the monthly budget across campaigns.
3. **Multiverso** (you are here) tests in a few cities and measures what the media really brought.
4. [**Prisma**](https://prisma-mmm.streamlit.app/?lang=en), the MMM, brings all channels together. The lift measured here helps
   calibrate the model.

With the real effect in hand, the budget is split again: Ícaro's calculator lets you enter how much of each channel is
incremental. The projects use different synthetic datasets, so the link is in the method, not in the numbers.
"""
