# LLM Universe

**A Python-based knowledge graph project exploring how structured relationships can be represented, queried, and eventually learned by large language models (LLMs).**

## Overview

LLM Universe is an experimental project designed to investigate how large language models understand and represent relationships between entities.

The project begins with a small, structured knowledge graph containing celestial objects such as Earth, Mars, the Sun, and the Moon. Each object is represented as a node, while relationships such as `orbits`, `is_a`, and `has` describe connections between nodes.

The long-term goal is to compare the relationships stored in a knowledge graph against the relationships an LLM can generate or infer.

## Features

### 1. Knowledge Graph Representation
- Nodes stored as Python dictionaries with metadata.
- Relationships represented as directed edges.
- Support for different entity types and parent relationships.
- Relationship validation using predefined rules.

### 2. Automatic Edge Generation
- Generates relationships using node metadata.
- Supports `orbits`, `is_a`, and `has`.
- Validates source and destination types.
- Prevents invalid relationships from being generated.

### 3. Adjacency Dictionaries
- Constructs incoming and outgoing adjacency structures.
- Groups neighboring nodes by relationship type.
- Enables efficient relationship-specific lookups.

Example outgoing adjacency dictionary:

```python
{
    "Earth": {"orbits": ["Sun"]},
    "Mars": {"orbits": ["Sun"]},
    "Sun": {"is_a": ["Star"]},
    "Star": {},
    "Moon": {"orbits": ["Earth"]}
}
```

### 4. Graph Querying
- Retrieves incoming and outgoing neighbors.
- Filters neighbors by relationship type.
- Uses dictionary-based indexing for efficient lookups.
- Handles invalid nodes through exception handling.

### 5. Graph-to-Text Conversion
- Converts graph edges into natural-language statements.
- Provides a foundation for future LLM-based experiments.

## Example Graph

The current graph contains relationships including:

```text
Earth --orbits--> Sun
Mars  --orbits--> Sun
Moon  --orbits--> Earth
Sun   --is_a---> Star
```

Each relationship is a directed edge containing three components:

```python
(source, relationship, destination)
```

For example:

```python
("Earth", "orbits", "Sun")
```

## Technical Details

**Language:** Python 3

**Core concepts:**
- Graph theory
- Directed graphs
- Adjacency lists and dictionaries
- Hash-based indexing
- Data structures and algorithms
- Time complexity analysis
- Knowledge representation

### Algorithmic Complexity

| Operation | Average Time Complexity |
|---|---|
| Build outgoing adjacency dictionary | O(V + E) |
| Build incoming adjacency dictionary | O(V + E) |
| Retrieve neighbors by relationship | O(1) |
| Build node type index | O(V) |

Here, `V` represents the number of nodes and `E` represents the number of edges.

Relationship lookups take O(1) average time to retrieve the stored neighbor list; processing all returned neighbors requires additional time proportional to the result size.

## Getting Started

### Prerequisites

- Python 3

### Installation

Clone the repository:

```bash
git clone https://github.com/EvanChunBU/llm-universe.git
cd llm-universe
```

### Running the Project

Run the graph implementation:

```bash
python3 graph.py
```

The current project focuses on building and testing the graph data structures. A dedicated command-line interface has not yet been implemented.

## Project Roadmap

- [x] Implement basic graph representation
- [x] Create node metadata and relationship rules
- [x] Implement automatic edge generation
- [x] Build incoming and outgoing adjacency dictionaries
- [x] Implement relationship-specific graph queries
- [x] Implement graph-to-text conversion
- [ ] Expand the graph with additional entities and relationships
- [ ] Develop systematic graph validation and testing
- [ ] Integrate an LLM for relationship generation
- [ ] Compare LLM-generated relationships against the original graph
- [ ] Evaluate accuracy and consistency
- [ ] Explore graph-based visualizations of LLM knowledge

## Research Objective

The central question motivating this project is:

**How accurately can a large language model reproduce, infer, and reason about relationships contained in a structured knowledge graph?**

Future experiments may investigate:
- Whether an LLM can reconstruct relationships from textual descriptions.
- How reliably it distinguishes valid relationships from invalid ones.
- Whether it can infer relationships that are not explicitly provided.
- How its outputs compare against a known ground-truth graph.

The knowledge graph provides a controlled foundation for these experiments.

## Project Status

**In Development**

The current implementation focuses on graph construction, relationship validation, adjacency indexing, and querying.

LLM integration and experimental evaluation are planned future stages.

## Author

**Evan Chun**

- [GitHub](https://github.com/EvanChunBU)
- [LinkedIn](https://www.linkedin.com/in/evan-chun-a688a23aa/)

## License

No license has been specified yet.
