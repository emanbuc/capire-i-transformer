---
layout: page
title: "L14 · Dal modello di base all'assistente"
---

**Obiettivo:** capire che cosa separa il nostro modello da un assistente come ChatGPT.

## Punti chiave

| Modello | Anno | Parametri | Blocchi |
|---|---|---|---|
| GPT-1 | 2018 | circa 117 milioni | 12 |
| GPT-2 | 2019 | circa 1,5 miliardi | 48 |
| GPT-3 | 2020 | 175 miliardi | 96 |
| Il nostro modello completo | | circa 71 milioni | 10 |

- A parità di architettura, più parametri e più dati danno modelli più capaci.
- Un **modello di base** sa solo continuare testi: a una domanda può rispondere con altre domande.
- Da modello di base ad assistente:
  1. **fine-tuning supervisionato** con risposte scritte da persone;
  2. **modello di ricompensa**, addestrato su classifiche di risposte fatte da persone;
  3. **RLHF**: il modello viene corretto per ottenere voti più alti.

## Demo

Nel [notebook di L16](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L16-hugging-face-demo.ipynb) (sezioni 1 e 2) la stessa domanda va a un modello di base e a un assistente.

---

Precedente: [L13](L13-la-variante-italiana-divina-commedia.html) · Successivo: [L15 · Encoder, decoder ed encoder-decoder](L15-encoder-decoder-ed-encoder-decoder.html) · [Programma]({{ site.baseurl }}/)
