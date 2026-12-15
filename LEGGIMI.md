# Fifties Desk Icons

Tema di icone in stile realistico: oggetti degli anni '50 resi con cromature,
bachelite, legno, vetro e carta, con ombre morbide e riflessi lucidi.
È pensato per LMDE / Linux Mint con Cinnamon.

## Installazione
```
git clone https://github.com/ugeen65/fifties-desk-icons.git
cd fifties-desk-icons
./install.sh               # installa il tema e lo attiva
```
Non serve sudo: il tema viene copiato in `~/.local/share`. Per disinstallare: `./uninstall.sh`.

Per attivarlo a mano: Impostazioni di sistema > Temi > Icone > **Fifties Desk Icons**.

## Gli oggetti
Browser → mappamondo · Terminale → monitor a tubo color crema · File → schedario ·
Editor → macchina da scrivere · Impostazioni → ingranaggi cromati · Musica → juke-box ·
Video → bobina di pellicola · Immagini → foto con bordo dentellato · Posta → busta di posta aerea ·
Calcolatrice → calcolatrice meccanica verde salvia · Computer → personal computer beige con floppy · Monitor di sistema → oscilloscopio ·
Chat → telefono a disco · Hypnotix → televisore in legno · Warpinator → razzo ·
Timeshift → orologio a raggiera · Backup → clessidra · Driver → valvola termoionica ·
Audio → radio a valvole · Archivi → valigia con adesivi di viaggio · Password → chiave antica.
Le cartelle sono cartelle sospese in cartoncino kraft, con la grana della carta, due lembi, i fori, le aste nere a gancio, la linguetta metallica con il cartellino e un simbolo stampato a inchiostro.
Il cestino è un secchio cromato a costine.

Le icone che il tema non disegna, come quelle simboliche del pannello, vengono prese da **Mint-Y**.

## Sorgenti
La cartella `src/` contiene gli script Python che generano le icone.
Servono `fonttools` e `rsvg-convert` (pacchetto `librsvg2-bin`).
Per rigenerare questa variante: `python3 src/build_icons.py build --brown` (crea `build/Fifties-Desk-Icons`).

## Licenza
Copyright (C) 2026 ugeen65. Il tema e gli script sono distribuiti con licenza
GNU GPL versione 3 (GPL-3.0). Il testo completo è nel file `LICENSE`.
