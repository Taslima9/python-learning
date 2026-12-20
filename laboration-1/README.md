# Laboration 1 – Flerstegs-API

## Beskrivning
Detta Python-program kommunicerar med skolans API
och hämtar en CTF-flagga automatiskt.

Programmet hämtar en token, verifierar den och
använder token och secret för att få ut flaggan.

## Krav
- Python 3
- Requests
- Anslutning till skolans Tailscale-nätverk

## Installation

```bash
pip install -r requirements.txt
```

## Kör programmet

```bash
python3 rest-api.py
```

## Resultat
Programmet skriver ut flaggan och visar hur lång
tid det tog att genomföra alla API-anrop.