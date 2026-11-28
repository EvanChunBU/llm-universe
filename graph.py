
# Nodes Dictionary
nodes = {

    "Earth": {
        "type": "planet",
        "parent": "Sun"
    },

    "Mars": {
        "type": "planet",
        "parent": "Sun"
    },

    "Sun": {
        "type": "star",
        "parent": None,
        "category": "Star"
    },

    "Star": {
        "type": "celestial body",
        "parent": None
    },

    "Moon": {
        "type": "moon",
        "parent": "Earth"
    }
}

test_nodes = nodes.copy()
test_nodes["Venus"] = {"type": "planet", "parent": "Earth"}
test_nodes["Phobos"] = {"type": "moon", "parent": "Mars"}

edges = [
    ("Earth", "orbits", "Sun"),
    ("Mars", "orbits", "Sun"),
    ("Sun", "is_a", "Star")
]

def get_out_neighbors(node, edges):
    """
        Find all outgoing neighbors of a node.
    """
    neighbors = []

    for edge in edges:
        if edge[0] == node:
            neighbors.append(edge[2])

    return neighbors


def get_incoming_neighbors(node, edges):
    """
    Find all incoming neighbors of a node.
    """
    neighbors = []

    for edge in edges:
        if edge[2] == node:
            neighbors.append(edge[0])

    return neighbors

def get_all_neighbors(node, edges):
    """
        Find neighbors connected in either direction.
    """
    neighbors = []

    for edge in edges:
        if edge[0] == node:
            neighbors.append(edge[2])
        elif edge[2] == node:
            neighbors.append(edge[0])

    return neighbors

def build_adjacency_list(nodes, edges):
    """
        Build an outgoing adjacency dictionary grouping destination nodes by relationship type.
    """

    adjacency = {}
    for node in nodes:
        adjacency[node] = {}
    for edge in edges:
        if edge[1] not in adjacency[edge[0]]:
            adjacency[edge[0]][edge[1]] = []
        adjacency[edge[0]][edge[1]].append(edge[2])

    return adjacency

def build_incoming_adjacency_list(nodes, edges):
    """
    Build an incoming adjacency list from the edge list.
    """

    adjacency = {}
    
    for node in nodes:
        adjacency[node] = {}

    for edge in edges:
        if edge[1] not in adjacency[edge[2]]:
            adjacency[edge[2]][edge[1]] = []
        adjacency[edge[2]][edge[1]].append(edge[0])

    return adjacency

"""
    functions replaced by get_neighbors_by_relationship, which accepts either adjacency dictionary to eliminate redundant code.
def get_incoming_by_relationship(incoming, node, relationship):
    
        Return all incoming neighbors connected to a node by a specified relationship.
    

    if node not in incoming:
        raise ValueError("Unsupported incoming node")
    orbiting_nodes = []
    for connection in incoming[node]:
        if connection[1] == relationship:
            orbiting_nodes.append(connection[0])
    return orbiting_nodes

def get_outgoing_by_relationship(outgoing, node, relationship):

        Return all outgoing neighbors connected to a node by a specified relationship.
    
    if node not in outgoing:
        raise ValueError("Unsupported outgoing node")
    orbiting_nodes = []
    for connection in outgoing[node]:
        if connection[1] == relationship:
            orbiting_nodes.append(connection[0])
    return orbiting_nodes
"""

def get_neighbors_by_relationship(dictionary, node, relationship):
    """
        Return neighbors matching a specified relationship using direct adjacency dictionary lookup.
    """

    if node not in dictionary:
        raise ValueError("node not in dictionary")
    return dictionary[node].get(relationship, [])


def build_empty_matrix(n):
    """
        Create an n-by-n adjacency matrix filled with zeros.
    """

    matrix = []

    for i in range(n):
        row = [0] * n
        matrix.append(row)

    return matrix


def build_node_index(nodes):
    """
    Build a hash map that associates each node with its index.
    """
    node_to_index = {}
    for i, node in enumerate(nodes):
        node_to_index[node] = i

    return node_to_index

def build_matrix_relationship(matrix, nodes, edges):
    """
    Populate an adjacency matrix using a hash map for efficient node lookups.
    """
    node_to_index = build_node_index(nodes)

    for edge in edges:
        matrix[node_to_index[edge[0]]][node_to_index[edge[2]]] = 1

    return matrix


def edge_to_sentence(edge, templates):
    """ 
    Converts edges to sentences
    """
    source = edge[0]
    relationship = templates[edge[1]]
    destination = edge[2]

    return f"{source} {relationship} {destination}."



def graph_to_sentences(edges, templates):
    """
    Convert all graph edges into natural-language sentences.
    """
    sentences = []

    for edge in edges:
        sentences.append(edge_to_sentence(edge,templates))

    return sentences

def is_valid_orbit(source, destination, nodes):
    """
    Check whether an orbit relationship satisfies our node-type rule.
    """
    return(nodes[source]["type"] == "planet" and nodes[destination]["type"] == "star")

relationship_rules = {
    "orbits": {
        "pairs": [
            ("planet", "star"),
            ("moon", "planet")
            ]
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


def is_valid_relationship(source, relationship, destination, nodes, relationship_rules):
    """  checks for two conditions:
    1. Does the source node have the type required by the relationship?
    2. Does the destination node have the type required by the relationship?
    """
    return (nodes[source]["type"] == relationship_rules[relationship]["source"] and nodes[destination]["type"] == relationship_rules[relationship]["destination"])

def has_correct_parent(source, destination, nodes):
    return (nodes[source]["parent"] == destination )

"""
    Old generate_edges
    Generate all permitted edges for a given relationship type
    Complexity: O(V^2)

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
"""


def build_type_index(nodes):
    """ 
    Rebuilds table sorted via types
    Complexity: O(V)
    """
    nodes_by_type = {}

    for node in nodes:
        node_type = nodes[node]["type"]

        if node_type not in nodes_by_type:
            nodes_by_type[node_type] = []

        nodes_by_type[node_type].append(node)

    return nodes_by_type

"""
    Generate type-compatible edges using node-type indexing.
    Replaced because inefficient as hell. :(

def generate_edges(nodes, relationship, relationship_rules):
    edges = []
    nodes_by_type = build_type_index(nodes)
    source_nodes = nodes_by_type[relationship_rules[relationship]["source"]]
    destination_nodes = nodes_by_type[relationship_rules[relationship]["destination"]]
    for source in source_nodes:
        for destination in destination_nodes:
            if (relationship == "orbits"):
                if (has_correct_parent(source,destination, nodes)):
                    edges.append((source, relationship, destination))
            else:
                edges.append((source, relationship, destination))
    return edges
"""


def generate_edges(nodes, relationship, relationship_rules):
    """
    Generate edges using type-based indexing and relationship-specific rules.
    """
    edges = []
    nodes_by_type = build_type_index(nodes)
    pairs = relationship_rules["orbits"]["pairs"]
    
    if relationship == "orbits":
        for item in pairs:
            source_type = item[0]
            destination_type = item[1]
            source_nodes = nodes_by_type.get(source_type, [])

            for source in source_nodes:
                destination = nodes[source].get("parent")
                if destination in nodes:
                    if nodes[destination]["type"] == destination_type:
                                    edges.append((source, relationship, destination))

    elif relationship == "has":
        moon_nodes = nodes_by_type.get("moon",[])
        for moon in moon_nodes:
            parent = nodes[moon].get("parent", None)
            if parent in nodes and nodes[parent]["type"] == "planet":
                edges.append((parent, relationship, moon))

    elif relationship == "is_a":
        source_nodes = nodes_by_type.get(relationship_rules[relationship]["source"],[])

        for source in source_nodes:
            destination = nodes[source].get("category", None)
            if destination in nodes:
                if nodes[destination]["type"] == relationship_rules[relationship]["destination"]:
                    edges.append((source, relationship, destination))

    else:
        raise ValueError("Unsupported Relationship")

    return edges

"""
    previous test calls
print(build_type_index(nodes))
print(generate_edges(nodes, "orbits", relationship_rules))
print(generate_edges(nodes, "is_a", relationship_rules))
print(generate_edges(nodes, "has", relationship_rules))

try:
    generate_edges(nodes, "eats", relationship_rules)

except ValueError as e:
    if str(e) == "Unsupported Relationship":
        print("Test passed")
    else:
        print("Test failed: Unexpected error message")

else:
    print("Test failed: No exception was raised")

print(generate_edges(test_nodes, "orbits", relationship_rules))
print(generate_edges(test_nodes, "has", relationship_rules))

print(build_incoming_adjacency_list(nodes, edges))
all_edges = generate_edges(nodes, "orbits", relationship_rules) + generate_edges(nodes, "is_a", relationship_rules)
print(build_incoming_adjacency_list(nodes, all_edges))
print(build_adjacency_list(nodes, all_edges))

incoming = build_incoming_adjacency_list(nodes, all_edges)

print(get_incoming_by_relationship(incoming, "Sun", "orbits"))
print(get_incoming_by_relationship(incoming, "Star", "is_a"))

try:
    get_incoming_by_relationship(incoming, "Jupiter", "orbits")

except ValueError as e:
    if str(e) == "Unsupported incoming node":
        print("Test passed")
    else:
        print("Test failed: Unexpected error message")

else:
    print("Test failed: No exception was raised")

"""

all_edges = generate_edges(nodes, "orbits", relationship_rules) + generate_edges(nodes, "is_a", relationship_rules)

# Build adjacency dictionaries
outgoing = build_adjacency_list(nodes, all_edges)
incoming = build_incoming_adjacency_list(nodes, all_edges)

# Test outgoing neighbors
print(get_neighbors_by_relationship(outgoing, "Earth", "orbits"))

# Test incoming neighbors
print(get_neighbors_by_relationship(incoming, "Sun", "orbits"))

# Test classification relationships
print(get_neighbors_by_relationship(outgoing, "Sun", "is_a"))

# Test incoming classification
print(get_neighbors_by_relationship(incoming, "Star", "is_a"))

print(get_neighbors_by_relationship(outgoing, "Earth", "is_a"))

print(build_adjacency_list(nodes, all_edges))

print(get_neighbors_by_relationship(outgoing, "Earth", "orbits"))
print(get_neighbors_by_relationship(outgoing, "Earth", "is_a"))
print(build_incoming_adjacency_list(nodes, all_edges))