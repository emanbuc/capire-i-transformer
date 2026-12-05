---
layout: page
title: "L15 · Encoder, decoder ed encoder-decoder"
---

**Obiettivo:** collocare il nostro modello nella famiglia dei Transformer.

## Punti chiave

- Il Transformer originale (2017) ha due parti:
  - l'**encoder** legge tutta la frase, con attenzione **non** mascherata;
  - il **decoder** genera un token alla volta, con attenzione mascherata, e consulta l'uscita dell'encoder.
- Il nostro modello è un **decoder**.
- Per tradurre "I like peaches": l'encoder legge la frase una volta; il decoder parte da un token di inizio e genera "Mi", "piacciono", "le", "pesche", fino al token di fine.

| Famiglia | Adatta a | Esempi |
|---|---|---|
| Solo decoder | generare testo | GPT, Llama |
| Encoder-decoder | da sequenza a sequenza: tradurre, riassumere | T5, BART |
| Solo encoder | rappresentare e classificare testi | BERT |

## Per approfondire

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762): lo schema originale con encoder e decoder.

---

Precedente: [L14](L14-dal-modello-di-base-all-assistente.html) · Successivo: [L16 · Usare modelli pre-addestrati](L16-usare-modelli-pre-addestrati.html) · [Programma]({{ site.baseurl }}/)
