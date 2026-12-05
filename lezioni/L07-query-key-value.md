---
layout: page
title: "L07 · Query, key e value"
---

**Obiettivo:** calcolare a mano l'attenzione di una parola.

## Punti chiave

- Da ogni embedding si ricavano tre vettori: **query** (la domanda), **key** (come la parola si presenta), **value** (il contenuto che passa).
- Il calcolo dell'attenzione per una parola:
  1. prodotto scalare tra la sua query e la key di ogni parola;
  2. divisione per la radice della dimensione delle key;
  3. softmax → pesi di attenzione;
  4. somma pesata dei value → nuovo vettore.
- In "ho mangiato una pesca", "pesca" dà il 62% dell'attenzione a "mangiato" e il suo vettore pende verso "cibo".
- Tutto insieme: Attention(Q, K, V) = softmax(Q Kᵀ / √d_k) V

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L07-L08-attenzione-a-mano-demo.ipynb): i calcoli del video in Python, con la tabella di attenzione.
- [Esercitazione](../esercitazioni/L07-L08-attenzione.html): "andiamo a pesca al lago".

---

Precedente: [L06](L06-softmax.html) · Successivo: [L08 · Maschera causale e attenzione multi-testa](L08-maschera-causale-e-multi-testa.html) · [Programma]({{ site.baseurl }}/)
