# Processos Estocásticos — UFC 2026.2 (Turma 01)

Trabalhos computacionais da disciplina **Processos Estocásticos**
(TI0112 — EngComp / TIP7100 — PPGETI), Universidade Federal do Ceará.

**Professor:** Dr. Guilherme de Alencar Barreto
**Aluno:** *(preencher)*

---

## Conteúdo

| Trabalho | Notebook | PDF | Executar |
|---|---|---|---|
| **3º Trabalho Computacional** — sinal periódico + AWGN, FAC, DEP e filtragem passa-baixa | [`03_TC3/`](03_TC3/TC3_ProcessosEstocasticos.ipynb) | [PDF](03_TC3/TC3_ProcessosEstocasticos.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Guilherme99/processos-estocastico/blob/main/03_TC3/TC3_ProcessosEstocasticos.ipynb) |
| Tutorial: simulação de processos AR(p) e estimação por Yule-Walker | [`01_tutorial_ARp/`](01_tutorial_ARp/Tutorial_AR2_YuleWalker.ipynb) | [PDF](01_tutorial_ARp/Tutorial_AR2_YuleWalker.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Guilherme99/processos-estocastico/blob/main/01_tutorial_ARp/Tutorial_AR2_YuleWalker.ipynb) |
| Tutorial: filtragem passa-baixa de sinais de áudio | [`02_tutorial_filtragem/`](02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.ipynb) | [PDF](02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Guilherme99/processos-estocastico/blob/main/02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.ipynb) |

Os três notebooks estão **executados e com as saídas salvas**: o GitHub renderiza cada um
por completo, com figuras e resultados numéricos, sem necessidade de executar nada para a
leitura. Para reexecutar, basta clicar no selo do Colab.

A versão em PDF de cada relatório (gerada a partir do próprio notebook, com código,
figuras e discussão) está na mesma pasta do notebook correspondente. Nos PDFs, os
reprodutores de áudio aparecem como uma nota: os arquivos `.wav` ficam nas pastas de
saída deste repositório.

---

## Como executar

Os notebooks são **autocontidos**: basta clicar no selo do Colab e usar
`Ambiente de execução → Executar tudo`. Nenhum arquivo precisa ser carregado manualmente.
As dependências (`numpy`, `scipy`, `matplotlib`) já vêm pré-instaladas no Colab.

- **TC3** e **Tutorial AR(p)**: não dependem de dado externo algum — todos os sinais são
  gerados por fórmula.
- **Tutorial de filtragem**: o único que usa dado externo (a gravação de voz). O notebook o
  baixa automaticamente deste repositório, pela variável `URL_AUDIO` já preenchida.

Localmente:

```bash
pip install numpy scipy matplotlib jupyter
git clone https://github.com/Guilherme99/processos-estocastico.git
cd processos-estocastico
jupyter notebook
```

Todos os resultados são **reprodutíveis**: a semente do gerador pseudoaleatório está
fixada (`SEED = 42`), de modo que reexecutar produz exatamente os mesmos valores
numéricos e as mesmas figuras.

---

## TC3 — estrutura das saídas

Cada questão grava suas figuras e áudios em pasta própria, criada automaticamente
na execução:

```
03_TC3/
├── TC3_ProcessosEstocasticos.ipynb   <- relatório + código
├── Q1_1_sinal/                       fig_1_1_sinal.png
├── Q1_2_FAC/                         fig_1_2_FAC.png
├── Q1_3_DEP/                         fig_1_3_DEP.png
│                                     fig_1_3_wiener_khinchin.png
├── Q1_4_demonstracao/
├── Q2_1_sinal_ruidoso/               fig_2_1_sinal_ruidoso.png
├── Q2_2_audios/                      01_sinal_sem_ruido.wav
│                                     02_sinal_com_ruido.wav
├── Q2_3_filtragem/                   03a_media_movel_L1_degenerado.wav
│                                     03b_media_movel_L3.wav
│                                     04_filtrado_butterworth_pb.wav
│                                     05_filtrado_passa_faixa.wav
│                                     fig_2_3a_busca_hiperparametros.png
│                                     fig_2_3b_resposta_frequencia.png
│                                     fig_2_3c_formas_de_onda.png
└── Q2_4_FAC_DEP_ruidoso/             fig_2_4_FAC_DEP_ruidoso.png
```

---

## TC3 — principais resultados

O sinal $x(t)=\sin(10\omega t)\sin(\omega t)$ com $F_0=440$ Hz decompõe-se, pela
identidade produto-soma, em

$$x(t)=\tfrac12\cos(2\pi\cdot 9F_0 t)-\tfrac12\cos(2\pi\cdot 11F_0 t)$$

| Grandeza | Valor obtido | Valor teórico |
|---|---|---|
| Potência do sinal $P_x$ | 0,250000 | 1/4 |
| Raias da DEP | 3960 Hz e 4840 Hz | $9F_0$ e $11F_0$ |
| Potência de cada raia | 0,125000 | 1/8 |
| Período da FAC | 22,725 lags → 440,044 Hz | $1/F_0$ = 22,727 lags |
| SNR de entrada | 13,94 dB | 13,98 dB |
| Salto da FAC em $\tau=0$ | +0,01013 | $\sigma_\varepsilon^2$ = 0,01 |

**Resultado central:** a filtragem passa-baixa é *estruturalmente inadequada* para este
sinal. Como o conteúdo útil ocupa 3960–4840 Hz — colado à frequência de Nyquist de
5000 Hz —, a busca em grade converge para hiperparâmetros degenerados ($L=1$,
$\alpha=0{,}989$), equivalentes a não filtrar. Um passa-faixa de 3800–4900 Hz, em
contraste, eleva a SNR de 13,94 para 18,92 dB.

---

## Tutorial AR(p) — principais resultados

Processo AR(2) com $a_1=0{,}3$, $a_2=0{,}6$, $\sigma_\nu^2=0{,}15$, $N=10000$.

| Grandeza | Estimado | Teórico |
|---|---|---|
| Variância $\sigma_x^2$ | 0,5626 | 0,5357 (+5,0 %) |
| $\rho(1)$ / $\rho(2)$ | 0,763 / 0,832 | 0,750 / 0,825 |
| $\hat a_1$ (Yule-Walker) | 0,30695 | 0,30 |
| $\hat a_2$ (Yule-Walker) | 0,59893 | 0,60 |
| $\hat\sigma_\nu^2$ | 0,1466 | 0,15 |
| $R^2$ do preditor | 0,7317 | 0,7318 (limite amostral) |
| Ljung-Box (20 lags) | $Q=16{,}5$, $p=0{,}56$ | resíduos brancos ✓ |
| Detecção de anomalias ($\kappa=4$) | 100/100 eventos | 1 falso positivo genuíno |

**Achado notável — efeito de eco:** cada *outlier* corrompe também as predições em $t+1$ e
$t+2$, porque o preditor AR(2) os usa como entrada. Dos 164 "falsos positivos" da contagem
amostra-a-amostra, **163 (99,4 %) são ecos** de anomalias verdadeiras. Avaliando por evento,
restam 100 % de detecção e apenas **1** falso positivo genuíno.

---

## Tutorial de filtragem — principais resultados

Sinal de voz do autor (7,37 s, 48 kHz, mono, 16 bits após decodificação do Opus), com AWGN
de $\sigma_\epsilon^2 = 0{,}5$.

| Condição | Hiperparâmetro | SNR | Ganho |
|---|---|---|---|
| Sinal ruidoso | — | −16,39 dB | — |
| Suavização exponencial | $\alpha = 0{,}027$ ($f_c \approx 209$ Hz) | +0,23 dB | **+16,62 dB** |
| Média móvel causal | $L = 50$ | −0,68 dB | +15,72 dB |
| Média móvel centralizada | $L = 50$ | +0,43 dB | **+16,82 dB** |
| *Média móvel, grade estendida* | *$L = 118$* | *+2,85 dB* | *+19,24 dB* |

**Achados:**

1. **Atraso de grupo.** As versões causal e centralizada têm resposta em magnitude idêntica e
   removem a mesma quantidade de ruído. A diferença de 1,1 dB vem só do atraso de $(L-1)/2$
   amostras da causal — compensando-o, as SNR **coincidem exatamente**.
2. **A grade $L\in[1,50]$ do enunciado é estreita demais para 48 kHz.** A busca converge para
   a borda; o ótimo real é $L=118$ (primeiro nulo em 407 Hz, coerente com o $f_c$ do filtro
   exponencial). A faixa foi dimensionada para áudio a ~22 kHz, como o `ana1.wav` do professor.
3. **Robustez inconclusiva.** Em $\sigma_\epsilon^2\in[0{,}5,1]$ o ganho é constante e a
   reotimização não muda nada — mas porque ela sempre devolve a borda $L=50$. O experimento
   não distingue robustez de saturação da grade.

**Contraste com o TC3:** lá o passa-baixa era estruturalmente inútil (sinal colado em
Nyquist); aqui rende quase +17 dB, porque a fala ocupa a base do espectro e o ruído se espalha
até 24 kHz.

---

## Integridade acadêmica

O relatório do TC3 inclui o **Anexo I — Declaração sobre o Uso de Inteligência
Artificial**, formulário oficial exigido pela
**Portaria nº 36/PRPPG/UFC**, de 30 de setembro de 2025.

> ⚠️ O **Art. 5º** dessa Portaria veda o uso de IA para gerar interpretações ou análises
> críticas e para redigir seções substantivas (resultados, discussão e conclusões).
> As seções de discussão devem ser revisadas e reescritas pelo autor antes da entrega.
> Consulte o professor da disciplina sobre a modalidade de uso admitida (Art. 6º).
