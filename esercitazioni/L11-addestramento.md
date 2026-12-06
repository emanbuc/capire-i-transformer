---
layout: page
title: "Esercitazione L11 · Cambiare un iperparametro"
---

**Obiettivi:** vedere come le scelte di progetto cambiano l'addestramento.

**Consegna:** apri il [notebook di addestramento](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb) con la GPU T4. Nella cella delle scelte modifica la configurazione **ridotta** in uno di questi modi, poi esegui tutto (le modifiche 1 e 2 sono più veloci della versione originale) e annota l'errore di validazione finale, il tempo e un campione di testo.

1. `num_blocchi=2` invece di 6.
2. `iterazioni=500` invece di 2000.
3. `contesto=32` invece di 256.

**Domande:**

- Quale modifica peggiora di più il testo generato? Perché?
- Con il contesto di 32 caratteri, che cosa non riesce più a fare il modello?

Quando hai finito: [soluzione](../soluzioni/L11-addestramento.html).
