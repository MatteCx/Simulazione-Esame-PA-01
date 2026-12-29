import unittest

from model.model import Model


def main():
    model = Model()
    model.build_graph(4, 600)
    model.get_top_hubs()




main()