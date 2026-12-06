---
layout: page
title: "Soluzione L11 · Cambiare un iperparametro"
---

I numeri esatti dipendono dalla tua esecuzione. Come riferimento, la configurazione ridotta originale arriva a un errore di validazione di circa 1,49. Questo è ciò che ci si aspetta:

- **2 blocchi:** l'addestramento è più veloce, ma l'errore di validazione finale resta più alto. Il modello impara le parole frequenti ma costruisce frasi meno coerenti: ha meno strati per combinare le informazioni.
- **500 passi:** il modello si ferma a metà strada. Probabilmente vedrai nomi e parole brevi, ma molti errori: semplicemente non ha avuto abbastanza correzioni.
- **Contesto di 32 caratteri:** il modello vede solo le ultime parole. Scrive parole corrette ma perde il filo: battute che cambiano argomento, nomi dei personaggi che non si alternano in modo sensato.

Di solito la modifica più dannosa è fermare l'addestramento troppo presto o ridurre molto il contesto; dipende comunque dai valori che scegli.

[Torna all'esercitazione](../esercitazioni/L11-addestramento.html)
