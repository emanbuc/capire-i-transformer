---
layout: page
title: "Soluzione L07-L08 · L'attenzione a mano"
---

[![Apri in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/soluzioni/L07-L08-attenzione/soluzione.ipynb)

- **Esercizio 1:** "pesca" dà il 51% dell'attenzione a "lago" e il 25% ad "andiamo". Il nuovo vettore è circa (0,06; 0,82) e pende verso "aperto", mentre in "ho mangiato una pesca" pendeva verso "cibo".
- **Esercizio 2:** con la maschera "pesca" vede solo "andiamo a pesca". Pende ancora verso "aperto", circa (0,14; 0,72), grazie ad "andiamo"; "lago" viene dopo e non si può guardare.

[Torna all'esercitazione](../esercitazioni/L07-L08-attenzione.html)
