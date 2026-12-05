---
layout: page
title: "L16 · Usare modelli pre-addestrati"
---

**Obiettivo:** usare modelli già addestrati con poche righe di codice.

## Punti chiave

- Addestrare un grande modello da zero richiede moltissimi dati, potenza di calcolo, soldi e competenze. Si parte quasi sempre da **modelli pre-addestrati**.
- **Hugging Face** raccoglie modelli, dataset, librerie (`transformers`) e demo (Spaces). Molti modelli si eseguono in proprio, con licenze diverse da modello a modello.
- La funzione **`pipeline`** prepara tokenizer e modello per un compito: generazione di testo, classificazione, immagini, audio.
- **Zero-shot:** il modello svolge un compito senza esempi, solo con la descrizione o le etichette. One-shot e few-shot: uno o pochi esempi.

## Demo

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L16-hugging-face-demo.ipynb): modello di base e assistente a confronto, riassunto, classificazione zero-shot di testi e immagini.

---

Precedente: [L15](L15-encoder-decoder-ed-encoder-decoder.html) · Successivo: [L17 · I parametri di generazione](L17-i-parametri-di-generazione.html) · [Programma]({{ site.baseurl }}/)
