import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def populate_dd_airline(self):
        # TODO: Popolare self._view.ddAirline con le compagnie ordinate per nome
        pass

    def handle_create_graph(self, e):
        # TODO
        pass

    def handle_reachable(self, e):
        # TODO
        pass

    def handle_search_tour(self, e):
        # TODO
        pass
