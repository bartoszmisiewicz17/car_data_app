"""
Główny moduł aplikacji webowej AutoBaza.
Wykorzystuje framework Flask do renderowania widoków i obsługi zapytań API.
"""

from flask import Flask, render_template, request
from database import init_db, get_all_cars, search_cars, get_stats

# Inicjalizacja instancji aplikacji Flask
app = Flask(__name__)

# Wymuszenie inicjalizacji bazy danych przy każdym starcie aplikacji
with app.app_context():
    init_db()

@app.route("/")
def index():
    """
    Główny kontroler aplikacji. Obsługuje wyświetlanie strony głównej.
    Pobiera parametry wyszukiwania i sortowania z adresu URL (metoda GET).
    Następnie przekazuje odpowiednie dane z bazy do szablonu HTML.
    """
    # Pobieranie parametrów z zapytania URL (domyślne wartości jeśli brak)
    sort_by = request.args.get("sort_by", "marka")
    order = request.args.get("order", "asc")
    search_query = request.args.get("q", "")

    # Logika wyboru odpowiedniej funkcji pobierającej dane z bazy
    if search_query:
        # Jeśli użytkownik coś wpisał w pole wyszukiwania, szukamy
        cars = search_cars(search_query)
    else:
        # W przeciwnym razie pobieramy wszystkie auta z odpowiednim sortowaniem
        cars = get_all_cars(sort_by=sort_by, order=order)

    # Pobieranie statystyk ogólnych o bazie danych
    stats = get_stats()

    # Zwracanie wyrenderowanego szablonu HTML wraz z przekazanymi danymi
    # TO WŁAŚNIE TUTAJ PRZEKAZUJEMY ZMIENNĄ 'stats' DO HTML-a!
    return render_template(
        "index.html", 
        cars=cars, 
        stats=stats, 
        current_sort=sort_by, 
        current_order=order, 
        current_query=search_query
    )

if __name__ == "__main__":
    # Uruchomienie serwera deweloperskiego na domyślnym porcie 5000
    app.run(debug=True, port=5000)