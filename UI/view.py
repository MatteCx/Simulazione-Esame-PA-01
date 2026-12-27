import flet as ft
from UI.alert import AlertManager


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "Programmazione Avanzata - Simulazione Esame 01 - Flight Delays"
        self._page.horizontal_alignment = "CENTER"
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._controller = None

        # Alert
        self.alert = AlertManager(page)

        # Controlli UI
        self.txtMinAirlines = None
        self.txtMinFlights = None
        self.btnCreateGraph = None

        self.ddStartAirport = None
        self.ddEndAirport = None
        self.btnAnalyze = None

        self.txtMaxLegs = None
        self.txtMaxDistance = None
        self.btnSearchItinerary = None

        self.txt_result = None

    def load_interface(self):
        self._title = ft.Text("Gestione Rete Aeroportuale e Rotte", color="blue", size=24)
        self._page.controls.append(self._title)

        # Row 1: Costruzione grafo
        self.txtMinAirlines = ft.TextField(label="Min Compagnie (X)", width=220)
        self.txtMinFlights = ft.TextField(label="Min Voli per Tratta (V)", width=220)
        self.btnCreateGraph = ft.ElevatedButton(
            text="Crea Grafo",
            on_click=self._controller.handle_create_graph
        )
        row1 = ft.Row(
            [self.txtMinAirlines, self.txtMinFlights, self.btnCreateGraph],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row1)

        # Row 2: Analisi connessioni e cammino minimo
        self.ddStartAirport = ft.Dropdown(label="Aeroporto Partenza", width=260, disabled=True)
        self.ddEndAirport = ft.Dropdown(label="Aeroporto Arrivo", width=260, disabled=True)
        self.btnAnalyze = ft.ElevatedButton(
            text="Analizza Connessioni",
            width=190,
            disabled=True,
            on_click=self._controller.handle_analyze_connections
        )
        row2 = ft.Row(
            [self.ddStartAirport, self.ddEndAirport, self.btnAnalyze],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row2)

        # Row 3: Parte 2 - Ricerca ricorsiva itinerario ottimo
        self.txtMaxLegs = ft.TextField(label="Max Tratte (M: 2-6)", width=220, disabled=True)
        self.txtMaxDistance = ft.TextField(label="Distanza Max (D_max mi)", width=220, disabled=True)
        self.btnSearchItinerary = ft.ElevatedButton(
            text="Cerca Itinerario Ottimo",
            width=210,
            disabled=True,
            on_click=self._controller.handle_search_itinerary
        )
        row3 = ft.Row(
            [self.txtMaxLegs, self.txtMaxDistance, self.btnSearchItinerary],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row3)

        # Area risultati
        self.txt_result = ft.ListView(expand=1, spacing=10, padding=20, auto_scroll=True)
        self._page.controls.append(self.txt_result)
        self._page.update()

    @property
    def controller(self):
        return self._controller

    @controller.setter
    def controller(self, controller):
        self._controller = controller

    def set_controller(self, controller):
        self._controller = controller

    def show_alert(self, messaggio: str):
        self.alert.show_alert(messaggio)

    def update_page(self):
        self._page.update()
