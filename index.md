---
layout: home
title: Home
---

Questo sito raccoglie il materiale di supporto per gli studenti del corso **«Capire i Transformer: come un'IA impara a scrivere, da Shakespeare a Dante»**: notebook Google Colab, esercitazioni con soluzioni e brevi note per ogni video.

Le lezioni complete sono disponibili sulla piattaforma lezione-online.it.

## Come usare i notebook

Ogni notebook si apre su Google Colab con il pulsante «Open in Colab». Serve solo un account Google. Le demo di addestramento usano la GPU T4 gratuita di Colab (*Runtime → Cambia tipo di runtime → T4 GPU*); tutte le altre funzionano anche senza GPU.

## Programma

### Modulo 1 · Dal testo ai numeri

| Video | Note | Demo ed esercitazioni |
|---|---|---|
| L01 · Cos'è un modello GPT | [note](lezioni/L01-cos-e-un-modello-gpt.html) | – |
| L02 · Tokenizzazione | [note](lezioni/L02-tokenizzazione.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L02-tokenizzazione-demo.ipynb) · [esercitazione](esercitazioni/L02-tokenizzazione.html) |
| L03 · Embedding | [note](lezioni/L03-embedding.html) | [esercitazione](esercitazioni/L03-embedding.html) |

### Modulo 2 · Perché i Transformer

| Video | Note | Demo ed esercitazioni |
|---|---|---|
| L04 · I modelli prima dei Transformer | [note](lezioni/L04-modelli-prima-dei-transformer.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L04-bag-of-words-demo.ipynb) · [esercitazione](esercitazioni/L04-bag-of-words.html) |
| L05 · Il Transformer a colpo d'occhio | [note](lezioni/L05-il-transformer-a-colpo-d-occhio.html) | – |

### Modulo 3 · Dentro l'attenzione

| Video | Note | Demo ed esercitazioni |
|---|---|---|
| L06 · Dai punteggi alle probabilità: la softmax | [note](lezioni/L06-softmax.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L06-softmax-demo.ipynb) · [esercitazione](esercitazioni/L06-softmax.html) |
| L07 · Query, key e value | [note](lezioni/L07-query-key-value.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L07-L08-attenzione-a-mano-demo.ipynb) · [esercitazione](esercitazioni/L07-L08-attenzione.html) |
| L08 · Maschera causale e attenzione multi-testa | [note](lezioni/L08-maschera-causale-e-multi-testa.html) | stessa demo ed esercitazione di L07 |
| L09 · Il blocco Transformer e il modello completo | [note](lezioni/L09-blocco-transformer-e-modello-completo.html) | – |

### Modulo 4 · Come impara: Shakespeare e Dante

| Video | Note | Demo ed esercitazioni |
|---|---|---|
| L10 · Preparare i dati di addestramento | [note](lezioni/L10-preparare-i-dati-di-addestramento.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L10-preparare-i-dati-demo.ipynb) · [esercitazione](esercitazioni/L10-preparare-i-dati.html) |
| L11 · Addestrare il modello su Shakespeare | [note](lezioni/L11-addestrare-il-modello-su-shakespeare.html) | [addestramento](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb) · [esercitazione](esercitazioni/L11-addestramento.html) |
| L12 · Che cosa ha imparato il modello | [note](lezioni/L12-che-cosa-ha-imparato-il-modello.html) | [modello già addestrato](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L12-modello-pre-addestrato.ipynb) · [esercitazione](esercitazioni/L12-overfitting.html) |
| L13 · La variante italiana: la Divina Commedia | [note](lezioni/L13-la-variante-italiana-divina-commedia.html) | [addestramento](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb) · [esercitazione](esercitazioni/L13-dante.html) |

### Modulo 5 · Dal modello di base all'assistente

| Video | Note | Demo ed esercitazioni |
|---|---|---|
| L14 · Dal modello di base all'assistente | [note](lezioni/L14-dal-modello-di-base-all-assistente.html) | – |
| L15 · Encoder, decoder ed encoder-decoder | [note](lezioni/L15-encoder-decoder-ed-encoder-decoder.html) | – |
| L16 · Usare modelli pre-addestrati | [note](lezioni/L16-usare-modelli-pre-addestrati.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L16-hugging-face-demo.ipynb) |
| L17 · I parametri di generazione | [note](lezioni/L17-i-parametri-di-generazione.html) | [demo](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L17-parametri-di-generazione-demo.ipynb) · [esercitazione](esercitazioni/L17-parametri-di-generazione.html) |
