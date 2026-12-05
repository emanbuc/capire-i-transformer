---
layout: page
title: "L04 · I modelli prima dei Transformer"
---

**Obiettivo:** capire dove si bloccavano i modelli precedenti, per capire perché i Transformer funzionano.

## Punti chiave

- **Bag of words:** un vettore con un 1 per ogni parola presente. Utile per compiti semplici come riconoscere lo spam, ma perde l'ordine: "il cane morde l'uomo" e "l'uomo morde il cane" diventano lo stesso vettore.
- **Reti ricorrenti (RNN):** leggono un token alla volta e si portano dietro uno **stato nascosto**, un riassunto di ciò che hanno letto.
- **Limiti delle RNN:**
  - dimenticano ciò che hanno letto molti passi prima;
  - sono difficili da addestrare sulle dipendenze lontane (scomparsa del gradiente);
  - non lavorano in parallelo.
- LSTM e GRU attenuano i problemi; la svolta arriva con l'**attenzione**.

## Demo ed esercitazione

- [Demo su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L04-bag-of-words-demo.ipynb): un piccolo bag of words in Python.
- [Esercitazione](../esercitazioni/L04-bag-of-words.html): somiglianza tra frasi e coppie ingannevoli.

---

Precedente: [L03](L03-embedding.html) · Successivo: [L05 · Il Transformer a colpo d'occhio](L05-il-transformer-a-colpo-d-occhio.html) · [Programma]({{ site.baseurl }}/)
