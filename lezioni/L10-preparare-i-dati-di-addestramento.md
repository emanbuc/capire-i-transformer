---
layout: page
title: "L10 · Preparare i dati di addestramento"
---

**Obiettivo:** capire come un testo diventa esempi da cui imparare.

## Punti chiave

- **Input e obiettivo** sono lo stesso pezzo di testo, spostato di un carattere: "First Citize" → "irst Citizen".
- Un pezzo di 256 caratteri contiene **256 previsioni**, imparate insieme grazie alla maschera causale.
- Nessuna etichetta scritta a mano: gli obiettivi vengono dal testo stesso.
- **Batch:** a ogni passo, 64 pezzi presi a caso.
- **Validazione:** il 10% del testo resta da parte per controllare se il modello generalizza.
- **Iperparametri:** scelte fatte prima di addestrare (contesto, embedding, teste, blocchi, dropout, batch, passi, passo di apprendimento).

## Le due configurazioni

| | Ridotta | Completa |
|---|---|---|
| Blocchi | 6 | 10 |
| Embedding | 384 | 768 |
| Teste | 6 | 12 |
| Contesto | 256 | 256 |
| Parametri | circa 11 milioni | circa 71 milioni |
| Passi | 3.000 | 5.000 |
| GPU | T4 gratuita | A100 o L4 (già addestrata dal docente) |

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L10-preparare-i-dati-demo.ipynb): input, obiettivo e batch sul testo di Shakespeare.
- [Esercitazione](../esercitazioni/L10-preparare-i-dati.html): gli esempi nascosti in un pezzo di testo.

---

Precedente: [L09](L09-blocco-transformer-e-modello-completo.html) · Successivo: [L11 · Addestrare il modello](L11-addestrare-il-modello-su-shakespeare.html) · [Programma]({{ site.baseurl }}/)
