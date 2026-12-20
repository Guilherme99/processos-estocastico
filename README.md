# Processos Estocásticos — UFC 2026.2 (Turma 01)

Trabalhos computacionais da disciplina **Processos Estocásticos**
(TI0112 — EngComp / TIP7100 — PPGETI), Universidade Federal do Ceará.

---

## Conteúdo

| Trabalho | Notebook | PDF | Executar |
|---|---|---|---|
| **1 — Tutorial AR(p)** — simulação de processos AR(p) e estimação por Yule-Walker | [`01_tutorial_ARp/`](01_tutorial_ARp/Tutorial_AR2_YuleWalker.ipynb) | [PDF](01_tutorial_ARp/Tutorial_AR2_YuleWalker.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Guilherme99/processos-estocastico/blob/main/01_tutorial_ARp/Tutorial_AR2_YuleWalker.ipynb) |
| **2 — Tutorial de filtragem** — filtragem passa-baixa de sinais de áudio | [`02_tutorial_filtragem/`](02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.ipynb) | [PDF](02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Guilherme99/processos-estocastico/blob/main/02_tutorial_filtragem/Tutorial_Filtragem_PassaBaixa.ipynb) |
| **3 — 3º Trabalho Computacional** *(avaliativo)* — sinal periódico + AWGN, FAC, DEP e filtragem passa-baixa | [`03_TC3/`](03_TC3/TC3_ProcessosEstocasticos.ipynb) | [PDF](03_TC3/TC3_ProcessosEstocasticos.pdf) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Guilherme99/processos-estocastico/blob/main/03_TC3/TC3_ProcessosEstocasticos.ipynb) |

Os três notebooks estão **executados e com as saídas salvas**: o GitHub renderiza cada um
por completo, com figuras e resultados numéricos, sem necessidade de executar nada para a
leitura. Para reexecutar, basta clicar no selo do Colab.

A versão em PDF de cada relatório (gerada a partir do próprio notebook, com código,
figuras e discussão) está na mesma pasta do notebook correspondente. Nos PDFs, os
reprodutores de áudio aparecem como uma nota: os arquivos `.wav` ficam nas pastas de
saída deste repositório.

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