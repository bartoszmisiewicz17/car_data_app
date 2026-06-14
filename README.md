# AutoBaza 🚗

Aplikacja webowa do przeglądania bazy samochodów.
**Stack:** Python · Flask · SQLite · HTML/CSS/JS (bez frameworków frontendowych)

---

## Struktura plików

```
car_app/
├── app.py              # Serwer Flask — trasy API i renderowanie HTML
├── database.py         # Logika SQLite: init, seed, zapytania
├── requirements.txt
├── cars.db             # Plik bazy danych (tworzony automatycznie)
├── templates/
│   └── index.html      # Główny szablon HTML
└── static/
    ├── css/
    │   └── style.css   # Wygląd aplikacji
    └── js/
        └── main.js     # Logika frontendu (fetch, karty, modal)
```

---

## Uruchomienie

```bash
# 1. Zainstaluj zależności
pip install -r requirements.txt

# 2. Uruchom serwer
python app.py
```

Otwórz przeglądarkę: **http://localhost:5000**

Baza danych `cars.db` tworzy się automatycznie przy pierwszym uruchomieniu.

---

## Funkcje

| Funkcja | Opis |
|---|---|
| Lista samochodów | Karty z marką, modelem, przebiegiem, spalaniem, mocą i ceną |
| Wyszukiwanie | Wyszukiwanie w czasie rzeczywistym po marce i modelu |
| Sortowanie | 5 kolumn, rosnąco/malejąco |
| Szczegóły | Modal z wykresami słupkowymi mocy i ceny na tle bazy |
| Statystyki | Pasek ze średnimi wartościami dla całej bazy |

---

## API Endpoints

| Endpoint | Opis |
|---|---|
| `GET /api/cars` | Lista wszystkich samochodów (`?sort_by=&order=`) |
| `GET /api/cars/<id>` | Jeden samochód po ID |
| `GET /api/search?q=` | Wyszukiwanie po marce/modelu |
| `GET /api/stats` | Statystyki zbiorcze |
