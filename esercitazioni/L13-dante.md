---
layout: page
title: "Esercitazione L13 · Il modello e la Divina Commedia"
---

**Obiettivi:** osservare che cosa impara il modello di un testo in versi italiano.

**Consegna:** apri il [notebook di addestramento](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb) con la GPU T4, scegli `CORPUS = "dante"` e la configurazione ridotta, esegui tutto.

1. Confronta la dimensione del vocabolario con quella di Shakespeare (65 caratteri).
2. Guarda gli ultimi campioni: il modello rispetta la lunghezza dei versi? Separa le terzine con una riga vuota? Fa rime?
3. Nella cella "Prova il modello" usa il prompt `Nel mezzo del cammin di nostra vita` con temperatura 0,3 e poi 1,2.

**Domande:**

- Che cosa impara meglio, la struttura delle terzine o le rime? Perché?
- Con temperatura bassa, il modello ripete il testo originale?

Quando hai finito: [soluzione](../soluzioni/L13-dante.html).
