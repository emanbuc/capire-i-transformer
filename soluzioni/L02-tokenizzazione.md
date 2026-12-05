---
layout: page
title: "Soluzione L02 · Tokenizzazione"
---

[![Apri in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/soluzioni/L02-tokenizzazione/soluzione.ipynb)

- **Esercizio 1:** il modello riceve `?` per ogni lettera accentata e non può più distinguerle tra loro: è lo stesso problema del token "sconosciuto".
- **Esercizio 2:** l'italiano richiede più token per parola, perché il tokenizer è costruito su testi in gran parte inglesi. A parità di finestra di contesto, il modello vede meno parole italiane.

[Torna all'esercitazione](../esercitazioni/L02-tokenizzazione.html)
