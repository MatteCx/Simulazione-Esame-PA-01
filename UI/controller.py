import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def populate_dd_airline(self):
        # TODO: Popolare self._view.ddAirline con le compagnie ordinate per nome
        self._view.ddAirline.options.clear()
        airline_companies = self._model.get_airlines()
        for airline_company in airline_companies:
            self._view.ddAirline.options.append(ft.DropdownOption(key=airline_company.id,text=str(airline_company)))

    def handle_create_graph(self, e):
        # TODO
        #Controllo dei valori inseriti
        if self._view.ddAirline.value is None:
            self._view.show_alert("Select an airline company")
            return
        Airline_company = self._view.ddAirline.value
        if self._view.txtMinDistance.value is None:
            self._view.show_alert("Enter a valid minimum distance (has to be an integer grater than 0)")
            return
        try:
            MinDistance = int(self._view.txtMinDistance.value)
            if MinDistance < 0:
                self._view.show_alert("Enter a valid minimum distance\n(has to be an integer grater then or equal to 0)")
                return
        except ValueError:
            self._view.show_alert("Enter a valid minimum distance\n(has to be an integer grater then or equal to 0)")
            return
        #Creazione grafo
        n_nodes, n_edges = self._model.build_graph(Airline_company, MinDistance)
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"Grafo creato, {n_nodes} nodi, {n_edges} archi."))
        #Print aeroporti nella ListView
        top_5 = self._model.get_top_hubs()
        self._view.txt_result.controls.append(ft.Text(f"Top 5 hub (out_degree):"))
        for i in range(len(top_5)):
            self._view.txt_result.controls.append(ft.Text(f"    {i+1}. {top_5[i][0]} | Rotte in uscita: {top_5[i][1]}"))
        #Attivazione comandi successivi
        self._view.ddStartAirport.disabled = False
        self._view.btnReachable.disabled = False
        self._view.txtNumLegs.disabled = False
        self._view.txtMaxTime.disabled = False
        self._view.btnSearchTour.disabled = False
        #Popola Start Airport dd
        self._view.ddStartAirport.options.clear()
        for airport in self._model.valid_start_airports():
            self._view.ddStartAirport.options.append(ft.DropdownOption(key=airport.id,text=str(airport)))


    def handle_reachable(self, e):
        # TODO
        if self._view.ddStartAirport.value is None:
            self._view.show_alert("Select a starting airport")
            return
        Starting_airport = self._view.ddStartAirport.value

        self._view.txt_result.controls.clear()
        N, n, airports = self._model.get_reachable_analysis(Starting_airport)
        self._view.txt_result.controls.append(ft.Text(f"Aeroporti raggiungibili -> {N}, di cui {n} direttamente"))
        for i in range(len(airports)):
            self._view.txt_result.controls.append(ft.Text(f"    {i+1}. {airports[i][0]} -- {round(airports[i][1], 2)} | voli:{airports[i][2]}"))

    def handle_search_tour(self, e):
        # TODO
        if self._view.ddStartAirport.value is None:
            self._view.show_alert("Select a starting airport")
            return
        Starting_airport = self._view.ddStartAirport.value
        try:
            n_tratte = int(self._view.txtNumLegs.value)
            if n_tratte < 2 or n_tratte > 5:
                self._view.show_alert("Enter a integer number of legs between 2 and 5")
                return
        except ValueError:
            self._view.show_alert("Enter a integer number of legs between 2 and 5")
            return
        try:
            max_time = float(self._view.txtMaxTime.value)
            if max_time <= 0:
                self._view.show_alert("Enter a valid maximum time (in minutes)")
                return
        except ValueError:
            self._view.show_alert("Enter a float number grater than 0")
            return
        self._model.find_optimal_tour(Starting_airport, n_tratte, max_time)
        optimal_path = self._model.optimal_tour
        time = self._model.time_on_flight
        n_flights = self._model.best_n_flights
        self._view.txt_result.controls.clear()
        self._view.txt_result.controls.append(ft.Text(f"K = {n_tratte}, T_max = {max_time} → Totale voli: {n_flights} | Durata: {time}"))
        for i in range(1, len(optimal_path)):
            origin = optimal_path[i-1]
            departure = optimal_path[i]
            min, num_voli = self._model.get_edge_data(origin, departure)
            self._view.txt_result.controls.append(ft.Text(f"    {i}. {origin.iata_code} ({origin.state}) -> {departure.iata_code} ({departure.state}) ({min} min, {num_voli} voli)"))