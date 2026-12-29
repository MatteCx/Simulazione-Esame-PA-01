import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._airlines = DAO.get_all_airlines()
        self._airports = DAO.get_all_airports()

    def get_airlines(self):
        return self._airlines

    def build_graph(self, airline_id: int, min_distance: int):
        # TODO
        pass

    def get_top_hubs(self, n: int = 5):
        # TODO
        pass

    def get_reachable_analysis(self, start_airport):
        # TODO
        pass

    def find_optimal_tour(self, start_airport, num_legs: int, max_time: float):
        # TODO
        pass
