---
layout: page
title: "L03 · Embedding"
---

**Obiettivo:** capire come i numeri acquistano un significato.

## Punti chiave

- Un token ID è solo un'etichetta: "gatto" = 300 e "cane" = 301 non dice che sono simili.
- Un **embedding** è un vettore di numeri (per esempio 768) associato a ogni token. I valori li impara il modello durante l'addestramento.
- Parole con significato simile hanno vettori vicini.
- Il **prodotto scalare** misura la somiglianza: si moltiplicano i numeri nella stessa posizione e si sommano i risultati.
- Con gli embedding si può fare aritmetica: *re − uomo + donna ≈ regina*.
- **Limite:** la stessa parola ha sempre lo stesso embedding. "Pesca" il frutto e "pesca" lo sport hanno lo stesso vettore. Serve l'**attenzione**, che vedremo nel modulo 3.

## Esercitazione

- [Esercitazione](../esercitazioni/L03-embedding.html): prodotto scalare, parola più simile, similarità del coseno.

---

Precedente: [L02](L02-tokenizzazione.html) · Successivo: [L04 · I modelli prima dei Transformer](L04-modelli-prima-dei-transformer.html) · [Programma]({{ site.baseurl }}/)
