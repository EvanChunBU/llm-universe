import random

nodes = [
    "Earth",
    "Mars",
    "Sun",
    "Star"
]

edges = [
    ("Earth", "orbits", "Sun"),
    ("Mars", "orbits", "Sun"),
    ("Sun", "is_a", "Star")
]

"""    Find all outgoing neighbors of a node.
"""
def get_out_neighbors(node, edges):
    neighbors = []

    for edge in edges:
        if edge[0] == node:
            neighbors.append(edge[2])

    return neighbors

"""    Find all incoming neighbors of a node.
"""
def get_incoming_neighbors(node, edges):
    neighbors = []

    for edge in edges:
        if edge[2] == node:
            neighbors.append(edge[0])

    return neighbors

"""    Find neighbors connected in either direction.
"""
def get_all_neighbors(node, edges):
    neighbors = []

    for edge in edges:
        if edge[0] == node:
            neighbors.append(edge[2])
        elif edge[2] == node:
            neighbors.append(edge[0])

    return neighbors

"""    Build an outgoing adjacency list from the edge list.
"""
def build_adjacency_list(nodes, edges):

    adjacency = {}

    for node in nodes:
        adjacency[node] = []

    for edge in edges:
        adjacency[edge[0]].append(edge[2])

    return adjacency

"""    Create an n-by-n adjacency matrix filled with zeros.
"""
def build_empty_matrix(n):
    matrix = []

    for i in range(n):
        row = [0] * n
        matrix.append(row)

    return matrix

"""    Build a hash map that associates each node with its index.
"""
def build_node_index(nodes):
    node_to_index = {}
    for i, node in enumerate(nodes):
        node_to_index[node] = i

    return node_to_index
"""    Populate an adjacency matrix using a hash map for efficient node lookups.
"""
def build_matrix_relationship(matrix, nodes, edges):
    node_to_index = build_node_index(nodes)

    for edge in edges:
        matrix[node_to_index[edge[0]]][node_to_index[edge[2]]] = 1

    return matrix

""" Converts edges to sentences
"""
def edge_to_sentence(edge, templates):
    source = edge[0]
    relationship = templates[edge[1]]
    destination = edge[2]

    return f"{source} {relationship} {destination}."


"""    Convert all graph edges into natural-language sentences.
"""
def graph_to_sentences(edges, templates):
    sentences = []

    for edge in edges:
        sentences.append(edge_to_sentence(edge,templates))

    return sentences
""" Check whether an orbit relationship satisfies our node-type rule.
"""
def is_valid_orbit(source, destination, nodes):
    return(nodes[source]["type"] == "planet" and nodes[destination]["type"] == "star")

relationship_rules = {
    "orbits": {
        "source": "planet",
        "destination": "star"
    },
    "is_a": {
        "source": "star",
        "destination": "celestial body"
    },
    "has": {
        "source": "planet",
        "destination": "moon"
    }
}

"""  checks for two conditions:
1. Does the source node have the type required by the relationship?
2. Does the destination node have the type required by the relationship?
"""
def is_valid_relationship(source, relationship, destination, nodes, relationship_rules):
    return (nodes[source]["type"] == relationship_rules[relationship]["source"] and nodes[destination]["type"] == relationship_rules[relationship]["destination"])

def has_correct_parent(source, destination, nodes):
    return (nodes[source]["parent"] == destination )


""" Generate all permitted edges for a given relationship type
    Complexity: O(V^2)
"""
def generate_edges(nodes, relationship, relationship_rules):
    edges = []

    for source in nodes:
        for destination in nodes:
            if (is_valid_relationship(source, relationship, destination, nodes, relationship_rules)):
                if (relationship == "orbits"):
                    if (has_correct_parent(source,destination, nodes)):
                        edges.append((source, relationship, destination))
                else:
                    edges.append((source, relationship, destination))
    return edges

""" rebuilds table sorted via types
    Complexity: O(V)
"""
def build_type_index(nodes):
    nodes_by_type = {}

    for node in nodes:
        node_type = nodes[node]["type"]

        if node_type not in nodes_by_type:
            nodes_by_type[node_type] = []

        nodes_by_type[node_type].append(node)

    return nodes_by_type

