---
layout: page
title: "Esercitazione L12 · Provocare l'overfitting"
---

**Obiettivi:** riconoscere l'overfitting nelle curve dell'errore.

**Consegna:** apri il [notebook di addestramento](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb) con la GPU T4. Nella cella delle scelte imposta `FRAZIONE_TESTO = 0.05`: il modello vedrà solo il 5% del testo di Shakespeare. Per vedere tutta la curva, imposta anche `FERMATI_IN_CASO_DI_OVERFITTING = False`. Esegui tutto e guarda il grafico finale e la verifica dell'overfitting stampata sotto.

**Domande:**

- A partire da quale passo la curva di validazione smette di scendere?
- I campioni di testo finali assomigliano a pezzi del testo originale? Prova a cercarne uno nel testo con Ctrl+F.
- Che cosa potresti cambiare per ridurre l'overfitting?

Quando hai finito: [soluzione](../soluzioni/L12-overfitting.html).
