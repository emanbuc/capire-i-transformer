---
layout: page
title: "L09 · Il blocco Transformer e il modello completo"
---

**Obiettivo:** montare il modello completo a partire dai suoi componenti.

## Punti chiave

- **Feed-forward:** lavora su ogni vettore da solo. Lo allarga di quattro volte, applica la funzione GELU e lo riporta alla dimensione originale.
- **Connessioni residue:** all'uscita si somma l'ingresso; aiutano l'addestramento di reti profonde.
- **Normalizzazione:** riporta i valori su una scala standard; rende l'addestramento più stabile.
- **Dropout:** durante l'addestramento azzera a caso una parte dei valori, per non imparare a memoria. È spento quando si genera testo.
- **Modello completo:** embedding + posizione → blocchi in catena → normalizzazione → un punteggio per ogni token del vocabolario → softmax.

## La configurazione del modello Shakespeare completo

| Parametro | Valore |
|---|---|
| Vocabolario | 65 caratteri |
| Finestra di contesto | 256 caratteri |
| Dimensione degli embedding | 768 |
| Teste di attenzione | 12 |
| Blocchi | 10 |
| Dropout | 10% |
| Parametri totali | circa 71 milioni |

Nel modulo 4 lo addestriamo: una versione ridotta sulla GPU gratuita di Colab e la versione completa già addestrata.

---

Precedente: [L08](L08-maschera-causale-e-multi-testa.html) · Successivo: [L10 · Preparare i dati](L10-preparare-i-dati-di-addestramento.html) · [Programma]({{ site.baseurl }}/)
