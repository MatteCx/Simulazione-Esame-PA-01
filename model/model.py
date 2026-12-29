import networkx as nx
from database.dao import DAO


class Model:
    def __init__(self):
        self._graph = nx.DiGraph()
        self._airlines = []
        self._airports = []
        self._airline_index = {}
        self._airport_index = {}
        self.get_all_airlines()
        self.get_all_airports()
        self.optimal_tour = []
        self.best_n_flights = 0
        self.num_legs = 0
        self.max_time = float(0)
        self.time_on_flight = float(0)

    def get_all_airlines(self):
        self._airlines = DAO.get_all_airlines()
        for airline in self._airlines:
            self._airline_index[airline.id] = airline

    def get_all_airports(self):
        self._airports = DAO.get_all_airports()
        for airport in self._airports:
            self._airport_index[airport.id] = airport

    def get_airlines(self):
        return self._airlines

    def build_graph(self, airline_id: int, min_distance: int):
        # TODO
        self._graph.clear()
        edges = DAO.get_edges(airline_id, min_distance)
        for edge in edges:
            self._graph.add_edge(self._airport_index[edge[0]], self._airport_index[edge[1]], weight=edge[2], n_voli=edge[3])
        return self._graph.number_of_nodes(), self._graph.number_of_edges()

    def get_edge_data(self, origin_airport: int, destination_airport: int):
        return self._graph[origin_airport][destination_airport]['weight'], self._graph[origin_airport][destination_airport]['n_voli']

    def valid_start_airports(self):
        return sorted([el for el in self._graph.nodes() if self._graph.out_degree(el) > 0],
                      key= lambda node: node.iata_code) #restituisco gli aeroporti da cui parte almeno un volo

    def get_top_hubs(self, n: int = 5):
        # TODO
        result = sorted([(el, self._graph.out_degree(el)) for el in self._graph.nodes()],
                        key=lambda node: (-self._graph.out_degree[node[0]], str(node[0].iata_code)))[:5]
        return result

    def get_reachable_analysis(self, start_airport):
        # TODO
        start_airport = self._airport_index[int(start_airport)]
        neighbors = sorted([(el, self._graph[start_airport][el]['weight'], self._graph[start_airport][el]['n_voli']) for el in self._graph.neighbors(start_airport)],
                           key=lambda node: (self._graph[start_airport][node[0]]['weight'], str(node[0].iata_code)))
        res = nx.descendants(self._graph, start_airport)
        return len(res), len(neighbors), neighbors

    def find_optimal_tour(self, start_airport, num_legs: int, max_time: float):
        # TODO
        start_airport = self._airport_index[int(start_airport)]
        self.optimal_tour = []
        self.best_n_flights = 0
        self.time_on_flight = float(0)
        self.num_legs = num_legs
        self.max_time = max_time
        self.recursion(start_airport, [start_airport], 0.0, 0) #
        print(self.optimal_tour)
        print(self.best_n_flights)

    def recursion(self, point, ps, t, nf): #punto, partial solution, num_legs, time, number of flights
        if len(ps) == self.num_legs + 1:
            if t <= self.max_time:
                if nf > self.best_n_flights:
                    self.best_n_flights = nf
                    self.optimal_tour = ps.copy()
                    self.time_on_flight = t
            return
        for el in self._graph.neighbors(point):
            if el.state != point.state and (el not in ps):
                ps.append(el)
                self.recursion(el, ps, t + self._graph[point][el]['weight'], nf + self._graph[point][el]['n_voli'])
                ps.pop()
