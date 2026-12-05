---
layout: page
title: "L13 · La variante italiana: la Divina Commedia"
---

**Obiettivo:** addestrare lo stesso modello su un testo italiano.

## Punti chiave

- Nel codice non c'è nessuna regola dell'inglese: basta cambiare il testo per cambiare lingua.
- Il vocabolario della Commedia contiene lettere accentate assenti in Shakespeare.
- Il testo è più corto: l'overfitting arriva prima.
- Il modello impara bene la struttura vicina (lunghezza delle righe, righe vuote tra le terzine, parole frequenti), molto meno le relazioni lontane come le rime.
- Il messaggio del corso: **la struttura del linguaggio emerge dagli esempi**, con un solo compito, indovinare il carattere successivo.

## Demo ed esercitazione

- [Notebook di addestramento su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb): nella prima cella scegli `CORPUS = "dante"`.
- [Esercitazione](../esercitazioni/L13-dante.html): che cosa impara il modello della Commedia?

---

Precedente: [L12](L12-che-cosa-ha-imparato-il-modello.html) · Successivo: [L14 · Dal modello di base all'assistente](L14-dal-modello-di-base-all-assistente.html) · [Programma]({{ site.baseurl }}/)
