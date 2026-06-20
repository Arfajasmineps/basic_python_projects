import random


class Vertex:

    def __init__(self, value):
        self.value = value
        self.edges = {}
        self.probabilities = {}


    def increment_edge(self, vertex):

        if vertex not in self.edges:
            self.edges[vertex] = 0

        self.edges[vertex] += 1



    def generate_probability_mapping(self):

        total = sum(self.edges.values())

        if total == 0:
            return


        for vertex, count in self.edges.items():
            self.probabilities[vertex] = count / total




class Graph:

    def __init__(self):
        self.vertices = {}



    def add_vertex(self, value):

        if value not in self.vertices:
            self.vertices[value] = Vertex(value)

        return self.vertices[value]



    def get_vertex(self, value):

        return self.vertices.get(value)



    def generate_probability_mapping(self):

        for vertex in self.vertices.values():
            vertex.generate_probability_mapping()



    def get_next_word(self, vertex):

        if not vertex.probabilities:

            return random.choice(
                list(self.vertices.values())
            )


        words = list(vertex.probabilities.keys())

        weights = list(vertex.probabilities.values())


        return random.choices(
            words,
            weights=weights,
            k=1
        )[0]