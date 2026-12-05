---
layout: page
title: "Soluzione L17 · Temperatura, top-k e top-p"
---

[![Apri in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/soluzioni/L17-parametri-di-generazione/soluzione.ipynb)

- **Esercizio 1:** con temperatura 0,5 "potente" e "addestrato" arrivano insieme a circa l'84%; con 2 la distribuzione si appiattisce e anche "banana" ha qualche possibilità.
- **Esercizio 2:** con top-k = 3 restano "potente", "addestrato" e "vulnerabile", con le probabilità rinormalizzate.
- **Esercizio 3:** con top-p = 0,9 restano 4 token, uno in più di top-k = 3. Con un modello più sicuro ne resterebbero di meno: top-p si adatta, top-k no.
- **Esercizio 4:** con top-k = 3 "banana" non esce mai: ha probabilità zero.

[Torna all'esercitazione](../esercitazioni/L17-parametri-di-generazione.html)
