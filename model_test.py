import unittest

from model.model import Model


def main():
    model = Model()
    nodes, edges = model.build_graph(4, 600)
    print(nodes)
    print(edges)
    model.get_top_hubs()





main()