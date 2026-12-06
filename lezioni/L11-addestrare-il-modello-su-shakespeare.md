---
layout: page
title: "L11 · Addestrare il modello su Shakespeare"
---

**Obiettivo:** addestrare il mini GPT e guardarlo imparare.

## Punti chiave

Un passo di addestramento:

1. **Previsione:** 65 probabilità per ogni posizione.
2. **Errore (cross-entropy):** basso se il modello ha dato alta probabilità al carattere giusto.
3. **Retropropagazione:** per ogni peso, in quale direzione spostarlo.
4. **Correzione:** un piccolo passo con l'ottimizzatore AdamW.

All'inizio l'errore vale poco più di **4**: ln(65) ≈ 4,17 è il valore di chi tira a indovinare tra 65 caratteri. Nella configurazione ridotta l'errore di validazione scende fino a circa **1,5**.

Dal rumore al teatro: caratteri a caso → spazi e a capo → nomi in maiuscolo seguiti da due punti → parole vere → battute plausibili. Nessuno ha spiegato al modello che cosa sia una parola.

## Demo ed esercitazione

- [Notebook di addestramento su Colab](https://colab.research.google.com/github/emanbuc/capire-i-transformer/blob/main/notebook/L11-L13-addestramento.ipynb): scegli *Runtime → Cambia tipo di runtime → T4 GPU*, poi *Esegui tutto*. Configurazione **ridotta**: circa 10-15 minuti sulla T4 (stima); i minuti stampati a ogni misura ti dicono quanto manca.
- [Esercitazione](../esercitazioni/L11-addestramento.html): cambia un iperparametro e confronta.

---

Precedente: [L10](L10-preparare-i-dati-di-addestramento.html) · Successivo: [L12 · Che cosa ha imparato il modello](L12-che-cosa-ha-imparato-il-modello.html) · [Programma]({{ site.baseurl }}/)
