---
layout: page
title: "L17 · I parametri di generazione"
---

**Obiettivo:** controllare come il modello sceglie il prossimo token.

## Punti chiave

- **Parametri del modello:** i pesi, fissati dall'addestramento. **Parametri di generazione:** scelte fatte a ogni uso.
- **Lunghezza massima:** limite superiore; il modello può fermarsi prima con un token di fine.
- **Greedy:** sempre il token più probabile; testo ripetitivo.
- **Campionamento:** estrazione secondo le probabilità; testo più vario.
- **Beam search:** tiene aperte più sequenze e sceglie la migliore nel complesso; utile per tradurre.
- **Top-k:** si sceglie solo tra i k token più probabili.
- **Top-p:** si sceglie tra i token più probabili fino a una probabilità totale p; si adatta alla sicurezza del modello.
- **Temperatura:** logit divisi per T prima della softmax. T bassa: prevedibile. T alta: creativo, fino all'incoerenza.

| Obiettivo | Scelta tipica |
|---|---|
| Risposte precise, codice | temperatura bassa |
| Racconti, idee | temperatura più alta + top-p |
| Traduzione | beam search |

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L17-parametri-di-generazione-demo.ipynb): lo stesso prompt con GPT-2 e strategie diverse.
- [Esercitazione](../esercitazioni/L17-parametri-di-generazione.html): scrivi tu temperatura, top-k e top-p.

---

Precedente: [L16](L16-usare-modelli-pre-addestrati.html) · [Programma]({{ site.baseurl }}/)
