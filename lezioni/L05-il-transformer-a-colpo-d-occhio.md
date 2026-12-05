---
layout: page
title: "L05 · Il Transformer a colpo d'occhio"
---

**Obiettivo:** seguire il percorso di un prompt dentro un Transformer.

## Punti chiave

1. Testo → token → token ID → **embedding**.
2. A ogni embedding si somma la **codifica della posizione**, perché il modello guarda tutti i token insieme.
3. Gli embedding attraversano una catena di **blocchi**. Ogni blocco ha due parti:
   - l'**attenzione**, che aggiorna ogni embedding guardando le altre parole;
   - una rete **feed-forward**, che elabora ogni embedding da solo.
4. Dall'ultimo blocco esce un punteggio per ogni token del vocabolario; la **softmax** lo trasforma in probabilità.
5. Si sceglie il prossimo token, lo si aggiunge e si ripete.

**Perché ha vinto:** lavora in parallelo, vede direttamente le parole lontane, si addestra meglio delle reti ricorrenti.

**Finestra di contesto:** il numero massimo di token che il modello vede insieme, prompt e testo generato compresi. Il nostro modello Shakespeare vede 256 caratteri.

## Per approfondire

- [Attention Is All You Need](https://arxiv.org/abs/1706.03762), l'articolo del 2017 che ha introdotto il Transformer.

---

Precedente: [L04](L04-modelli-prima-dei-transformer.html) · Successivo: [L06 · La softmax](L06-softmax.html) · [Programma]({{ site.baseurl }}/)
