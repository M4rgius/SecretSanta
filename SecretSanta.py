import random
import os

# Lista dei partecipanti
partecipanti = ["Daniele", "Paolo", "Marco", "Pasquale", "Robert", "Federico", "Sara", "Vincenco C.", "Donatella", "Vincenzo P.", "Lorenzo", "Marcello"]

#Funzione estrazione e non ripetizione del nome estratto
def assegna_secret_santa(nomi):
    destinatari = nomi[:]
    valido = False

    while not valido:
        random.shuffle(destinatari)
        valido = all(nomi[i] != destinatari[i] for i in range(len(nomi)))
    
    return dict(zip(nomi, destinatari))

#Creazione dell'assegnazione
def crea_file_assegnazioni(assegnazioni, cartella="secret_santa"):
    # Crea la cartella dove salvare i file
    os.makedirs(cartella, exist_ok=True)
    
    for donatore, destinatario in assegnazioni.items():
        nome_file = os.path.join(cartella, f"{donatore}.txt")
        with open(nome_file, "w", encoding="utf-8") as f:
            f.write(f"Ciao {donatore}!\n\n")
            f.write("Il tuo Secret Santa è...\n")
            f.write(f"🎁 {destinatario} 🎁\n")
            f.write("\nBuon divertimento e non dire nulla a nessuno!")
    
    print(f"\n✅ File creati nella cartella '{cartella}'.")
    print("Inviali alle persone corrispondenti e... buon Secret Santa!")

# Esegui il programma
assegnazioni = assegna_secret_santa(partecipanti)
crea_file_assegnazioni(assegnazioni)
