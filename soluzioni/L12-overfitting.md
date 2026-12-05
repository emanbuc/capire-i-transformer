---
layout: page
title: "Soluzione L12 · Provocare l'overfitting"
---

I numeri esatti dipendono dalla tua esecuzione. Questo è ciò che ci si aspetta:

- Con il 5% del testo (circa 50.000 caratteri) la curva di addestramento continua a scendere, mentre quella di validazione a un certo punto si ferma e poi risale: è **overfitting**.
- Gli ultimi campioni contengono spesso pezzi quasi identici al testo di addestramento: il modello lo ha imparato a memoria.
- Per ridurre l'overfitting: più testo, un modello più piccolo, più dropout, oppure fermare l'addestramento quando la curva di validazione smette di scendere.

[Torna all'esercitazione](../esercitazioni/L12-overfitting.html)
