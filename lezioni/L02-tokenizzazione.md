---
layout: page
title: "L02 · Tokenizzazione"
---

**Obiettivo:** capire come un testo diventa una sequenza di numeri.

## Punti chiave

- Le reti neurali lavorano solo con numeri: il testo viene tagliato in **token**, e ogni token riceve un numero, il **token ID**.
- La tabella token → numero si chiama **vocabolario**.
- Tre modi di tagliare il testo:
  - **parole**: token ricchi di significato, ma le parole rare diventano "sconosciute";
  - **caratteri**: vocabolario minuscolo, nessuna parola sconosciuta, ma ogni token dice poco;
  - **sotto-parole**: la via di mezzo usata dai modelli GPT.
- Un token non è una parola: in italiano servono di solito più token per parola che in inglese.

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L02-tokenizzazione-demo.ipynb): Shakespeare e Dante diventano numeri; confronto con il tokenizer dei modelli GPT.
- [Esercitazione](../esercitazioni/L02-tokenizzazione.html): caratteri sconosciuti e token per parola.

---

Precedente: [L01](L01-cos-e-un-modello-gpt.html) · Successivo: [L03 · Embedding](L03-embedding.html) · [Programma]({{ site.baseurl }}/)
