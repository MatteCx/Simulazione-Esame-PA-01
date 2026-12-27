import flet as ft
from UI.view import View
from model.model import Model


class Controller:
    def __init__(self, view: View, model: Model):
        self._view = view
        self._model = model

    def handle_create_graph(self, e):
        # TODO
        pass

    def handle_analyze_connections(self, e):
        # TODO
        pass

    def handle_search_itinerary(self, e):
        # TODO
        pass
