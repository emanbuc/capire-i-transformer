# Mini GPT a caratteri, scritto per il corso "Capire i Transformer".
# Ogni sezione "# %%" corrisponde a una cella dei notebook del modulo 4.
# Il codice privilegia la leggibilità rispetto alla velocità.

# %% [Tokenizer] Il tokenizer a caratteri (lezione L02)
class TokenizerCaratteri:
    """Trasforma testo in token ID e viceversa, un carattere alla volta."""

    def __init__(self, vocabolario):
        self.vocabolario = list(vocabolario)
        self.da_carattere_a_id = {c: i for i, c in enumerate(self.vocabolario)}
        self.da_id_a_carattere = {i: c for i, c in enumerate(self.vocabolario)}

    @classmethod
    def da_testo(cls, testo):
        return cls(sorted(set(testo)))

    def codifica(self, testo):
        return [self.da_carattere_a_id[c] for c in testo]

    def decodifica(self, ids):
        return "".join(self.da_id_a_carattere[int(i)] for i in ids)

    def __len__(self):
        return len(self.vocabolario)


# %% [Dati] Esempi di addestramento: input e obiettivo spostati di un token (lezione L10)
import torch

def prendi_batch(dati, dimensione_batch, contesto, dispositivo):
    """Sceglie a caso `dimensione_batch` pezzi di testo lunghi `contesto`.
    L'obiettivo è lo stesso pezzo spostato di un carattere in avanti."""
    inizi = torch.randint(len(dati) - contesto - 1, (dimensione_batch,))
    x = torch.stack([dati[i : i + contesto] for i in inizi])
    y = torch.stack([dati[i + 1 : i + contesto + 1] for i in inizi])
    return x.to(dispositivo), y.to(dispositivo)


# %% [Attenzione] Attenzione mascherata multi-testa (lezioni L07 e L08)
import math
import torch.nn as nn
import torch.nn.functional as F

class AttenzioneMultiTesta(nn.Module):
    def __init__(self, dim_embedding, num_teste, contesto, dropout):
        super().__init__()
        assert dim_embedding % num_teste == 0
        self.num_teste = num_teste
        self.dim_testa = dim_embedding // num_teste
        # Le matrici W_Q, W_K, W_V di tutte le teste, affiancate
        self.W_Q = nn.Linear(dim_embedding, dim_embedding, bias=False)
        self.W_K = nn.Linear(dim_embedding, dim_embedding, bias=False)
        self.W_V = nn.Linear(dim_embedding, dim_embedding, bias=False)
        self.mescola = nn.Linear(dim_embedding, dim_embedding)   # unisce le uscite delle teste
        self.dropout = nn.Dropout(dropout)
        # Maschera causale: True dove una parola guarderebbe il futuro (sopra la diagonale)
        futuro = torch.triu(torch.ones(contesto, contesto, dtype=torch.bool), diagonal=1)
        self.register_buffer("futuro", futuro)

    def forward(self, x):
        B, T, D = x.shape            # batch, token, dimensione embedding

        def dividi_in_teste(t):      # (B, T, D) -> (B, teste, T, dim_testa)
            return t.view(B, T, self.num_teste, self.dim_testa).transpose(1, 2)

        Q = dividi_in_teste(self.W_Q(x))
        K = dividi_in_teste(self.W_K(x))
        V = dividi_in_teste(self.W_V(x))

        punteggi = Q @ K.transpose(-2, -1) / math.sqrt(self.dim_testa)    # prodotti scalari / radice
        punteggi = punteggi.masked_fill(self.futuro[:T, :T], float("-inf"))  # maschera causale
        pesi = F.softmax(punteggi, dim=-1)                                  # softmax riga per riga
        pesi = self.dropout(pesi)
        uscita = pesi @ V                                                   # somma pesata dei value

        uscita = uscita.transpose(1, 2).contiguous().view(B, T, D)          # concatena le teste
        return self.dropout(self.mescola(uscita))


# %% [Blocco] Feed-forward e blocco Transformer (lezione L09)
class FeedForward(nn.Module):
    def __init__(self, dim_embedding, dropout):
        super().__init__()
        self.rete = nn.Sequential(
            nn.Linear(dim_embedding, 4 * dim_embedding),   # allarga di 4 volte
            nn.GELU(),
            nn.Linear(4 * dim_embedding, dim_embedding),   # torna alla dimensione originale
            nn.Dropout(dropout),
        )

    def forward(self, x):
        return self.rete(x)


class BloccoTransformer(nn.Module):
    def __init__(self, dim_embedding, num_teste, contesto, dropout):
        super().__init__()
        self.norm1 = nn.LayerNorm(dim_embedding)
        self.attenzione = AttenzioneMultiTesta(dim_embedding, num_teste, contesto, dropout)
        self.norm2 = nn.LayerNorm(dim_embedding)
        self.feed_forward = FeedForward(dim_embedding, dropout)

    def forward(self, x):
        x = x + self.attenzione(self.norm1(x))     # connessione residua
        x = x + self.feed_forward(self.norm2(x))   # connessione residua
        return x


# %% [Modello] Il modello completo (lezione L09)
class MiniGPT(nn.Module):
    def __init__(self, dim_vocabolario, contesto, dim_embedding, num_teste, num_blocchi, dropout):
        super().__init__()
        self.contesto = contesto
        self.embedding_token = nn.Embedding(dim_vocabolario, dim_embedding)
        self.embedding_posizione = nn.Embedding(contesto, dim_embedding)   # codifica della posizione imparata
        self.blocchi = nn.Sequential(*[
            BloccoTransformer(dim_embedding, num_teste, contesto, dropout) for _ in range(num_blocchi)
        ])
        self.norm_finale = nn.LayerNorm(dim_embedding)
        self.verso_vocabolario = nn.Linear(dim_embedding, dim_vocabolario)  # un punteggio per ogni token

    def forward(self, ids):
        B, T = ids.shape
        posizioni = torch.arange(T, device=ids.device)
        x = self.embedding_token(ids) + self.embedding_posizione(posizioni)
        x = self.blocchi(x)
        return self.verso_vocabolario(self.norm_finale(x))   # logit: (B, T, dim_vocabolario)

    def numero_parametri(self):
        return sum(p.numel() for p in self.parameters())


# %% [Generazione] Generare testo un carattere alla volta (lezioni L01 e L05)
@torch.no_grad()
def genera(modello, tokenizer, prompt, num_caratteri=300, temperatura=1.0):
    modello.eval()                                   # spegne il dropout
    dispositivo = next(modello.parameters()).device
    ids = torch.tensor([tokenizer.codifica(prompt)], device=dispositivo)
    for _ in range(num_caratteri):
        ids_visibili = ids[:, -modello.contesto:]    # al massimo la finestra di contesto
        logit = modello(ids_visibili)[:, -1, :]      # ci serve solo l'ultima posizione
        probabilita = F.softmax(logit / temperatura, dim=-1)
        prossimo = torch.multinomial(probabilita, num_samples=1)   # estrazione a caso secondo le probabilità
        ids = torch.cat([ids, prossimo], dim=1)
    return tokenizer.decodifica(ids[0].tolist())


# %% [Valutazione] Errore medio su dati di addestramento e di validazione (lezione L12)
@torch.no_grad()
def stima_errore(modello, dati_per_parte, dimensione_batch, contesto, dispositivo, num_batch=20):
    modello.eval()
    risultati = {}
    for nome, dati in dati_per_parte.items():
        errori = []
        for _ in range(num_batch):
            x, y = prendi_batch(dati, dimensione_batch, contesto, dispositivo)
            logit = modello(x)
            errori.append(F.cross_entropy(logit.view(-1, logit.size(-1)), y.view(-1)).item())
        risultati[nome] = sum(errori) / len(errori)
    modello.train()
    return risultati
