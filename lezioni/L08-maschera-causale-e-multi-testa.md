---
layout: page
title: "L08 · Maschera causale e attenzione multi-testa"
---

**Obiettivo:** impedire al modello di guardare il futuro e cogliere più relazioni insieme.

## Punti chiave

- Un modello che prevede la parola successiva non deve poterla vedere, altrimenti impara a copiare.
- **Maschera causale:** prima della softmax si mette meno infinito in tutte le caselle in cui una parola guarderebbe una parola successiva. Ogni parola vede solo sé stessa e le precedenti.
- **Attenzione multi-testa:** molte attenzioni in parallelo, ognuna con matrici proprie, per relazioni diverse. Le uscite si affiancano.
- Nel modello Shakespeare completo: 12 teste × 64 numeri = embedding da 768.

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L07-L08-attenzione-a-mano-demo.ipynb): sezioni 3 e 4.
- [Esercitazione](../esercitazioni/L07-L08-attenzione.html): esercizio 2.

---

Precedente: [L07](L07-query-key-value.html) · Successivo: [L09 · Il blocco Transformer e il modello completo](L09-blocco-transformer-e-modello-completo.html) · [Programma]({{ site.baseurl }}/)
