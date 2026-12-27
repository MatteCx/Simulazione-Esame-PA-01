import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._graph = nx.Graph()
        self._airports_list = []
        self.load_all_airports()

    def load_all_airports(self):
        self._airports_list = DAO.get_all_airports()

    def build_graph(self, min_airlines: int, min_flights: int):
        # TODO
        pass

    def get_connected_airports(self, airport):
        # TODO
        pass

    def get_shortest_distance_path(self, start_airport, end_airport):
        # TODO
        pass

    def find_optimal_itinerary(self, start_airport, end_airport, max_legs: int, max_distance: float):
        # TODO
        pass
