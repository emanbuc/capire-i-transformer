---
layout: page
title: "L12 · Che cosa ha imparato il modello"
---

**Obiettivo:** leggere le curve dell'errore e capire perché un modello più grande non è sempre migliore.

## Punti chiave

- **Errore di addestramento:** sul testo da cui il modello impara.
- **Errore di validazione:** sul 10% di testo mai usato per imparare.
- Se scendono insieme, il modello impara regole generali.
- Se l'addestramento scende e la validazione si ferma o risale, è **overfitting**: il modello impara a memoria.
- Dropout e dati di validazione servono a evitarlo e a scoprirlo; se succede, si tengono i pesi del punto in cui la validazione era più bassa.
- Il modello completo (71 milioni di parametri), su un solo milione di caratteri, va in overfitting: la validazione tocca il minimo (1,54) dopo 1.250 passi e poi risale fino a 2,91. Anche nel suo punto migliore non batte la ridotta (1,48).
- Più parametri servono solo se ci sono più dati.
- Rispetto a GPT: stessa architettura e stesso compito, ma scala di parametri e di dati molto diversa.

## Demo ed esercitazione

- [Il modello già addestrato su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L12-modello-pre-addestrato.ipynb): curve, campioni e prove con i tuoi prompt, senza aspettare l'addestramento.
- [Esercitazione](../esercitazioni/L12-overfitting.html): provoca l'overfitting.

---

Precedente: [L11](L11-addestrare-il-modello-su-shakespeare.html) · Successivo: [L13 · La Divina Commedia](L13-la-variante-italiana-divina-commedia.html) · [Programma]({{ site.baseurl }}/)
