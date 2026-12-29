import flet as ft
from UI.alert import AlertManager


class View:
    def __init__(self, page: ft.Page):
        self._page = page
        self._page.title = "Programmazione Avanzata - Simulazione Esame 01-bis - Flight Delays"
        self._page.horizontal_alignment = "CENTER"
        self._page.theme_mode = ft.ThemeMode.LIGHT
        self._controller = None

        # Alert
        self.alert = AlertManager(page)

        # Controlli UI
        self.ddAirline = None
        self.txtMinDistance = None
        self.btnCreateGraph = None

        self.ddStartAirport = None
        self.btnReachable = None

        self.txtNumLegs = None
        self.txtMaxTime = None
        self.btnSearchTour = None

        self.txt_result = None

    def load_interface(self):
        self._title = ft.Text("Rete di Voli per Compagnia Aerea", color="blue", size=24)
        self._page.controls.append(self._title)

        # Row 1: Selezione compagnia e costruzione grafo
        self.ddAirline = ft.Dropdown(label="Compagnia Aerea", width=300)
        self._controller.populate_dd_airline()

        self.txtMinDistance = ft.TextField(label="Distanza Minima (D_min mi)", width=220)
        self.btnCreateGraph = ft.Button(
            content="Crea Grafo",
            on_click=self._controller.handle_create_graph
        )
        row1 = ft.Row(
            [self.ddAirline, self.txtMinDistance, self.btnCreateGraph],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row1)

        # Row 2: Analisi raggiungibilità
        self.ddStartAirport = ft.Dropdown(label="Aeroporto Partenza", width=300, disabled=True)
        self.btnReachable = ft.Button(
            content="Aeroporti Raggiungibili",
            width=210,
            disabled=True,
            on_click=self._controller.handle_reachable
        )
        row2 = ft.Row(
            [self.ddStartAirport, self.btnReachable],
            alignment=ft.MainAxisAlignment.CENTER
        )
        self._page.controls.append(row2)

        # Row 3: Parte 2 - Ricerca ricorsiva tour ottimo
        self.txtNumLegs = ft.TextField(label="Numero Tratte (K: 2-5)", width=220, disabled=True)
        self.txtMaxTime = ft.TextField(label="Tempo Max Volo (T_max min)", width=240, disabled=True)
        self.btnSearchTour = ft.Button(
            content="Cerca Tour Ottimo",
            width=200,
            disabled=True,
            on_click=self._controller.handle_search_tour
        )
        row3 = ft.Row(
            [self.txtNumLegs, self.txtMaxTime, self.btnSearchTour],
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
