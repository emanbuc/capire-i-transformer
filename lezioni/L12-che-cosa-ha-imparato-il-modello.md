---
layout: page
title: "L12 · Che cosa ha imparato il modello"
---

**Obiettivo:** leggere le curve dell'errore e usare il modello completo.

## Punti chiave

- **Errore di addestramento:** sul testo da cui il modello impara.
- **Errore di validazione:** sul 10% di testo mai usato per imparare.
- Se scendono insieme, il modello impara regole generali.
- Se l'addestramento scende e la validazione si ferma o risale, è **overfitting**: il modello impara a memoria.
- Dropout e dati di validazione servono a evitarlo e a scoprirlo.
- Il modello completo (71 milioni di parametri) scrive meglio ma, su un solo milione di caratteri, rischia di memorizzare.
- Rispetto a GPT: stessa architettura e stesso compito, ma scala di parametri e di dati molto diversa.

## Demo ed esercitazione

- [Il modello completo già addestrato su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L12-modello-pre-addestrato.ipynb): curve, campioni e prove con i tuoi prompt.
- [Esercitazione](../esercitazioni/L12-overfitting.html): provoca l'overfitting.

---

Precedente: [L11](L11-addestrare-il-modello-su-shakespeare.html) · Successivo: [L13 · La Divina Commedia](L13-la-variante-italiana-divina-commedia.html) · [Programma]({{ site.baseurl }}/)
