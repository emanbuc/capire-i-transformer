---
layout: page
title: "L06 · Dai punteggi alle probabilità: la softmax"
---

**Obiettivo:** trasformare punteggi qualsiasi in probabilità.

## Punti chiave

- I **logit** sono i punteggi grezzi di uno strato: numeri qualsiasi.
- La **softmax** li trasforma in probabilità in due passi: e elevato a ogni logit, poi diviso la somma.
- Esempio: logit 2 · 1 · 0,1 → probabilità 0,66 · 0,24 · 0,10.
- Se un logit domina, prende quasi tutto; se sono simili, le probabilità restano simili.
- Un logit a **meno infinito** riceve probabilità zero: servirà per la maschera causale (L08).

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L06-softmax-demo.ipynb): la softmax passo per passo, con grafici.
- [Esercitazione](../esercitazioni/L06-softmax.html): scrivi la tua softmax.

---

Precedente: [L05](L05-il-transformer-a-colpo-d-occhio.html) · Successivo: [L07 · Query, key e value](L07-query-key-value.html) · [Programma]({{ site.baseurl }}/)
