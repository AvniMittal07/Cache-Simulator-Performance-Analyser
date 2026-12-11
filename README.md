# Cache Simulation Analyser

A Python-based Cache Replacement Algorithm Simulator developed as a **First-Year Course Project** under the guidance of my professor.

The project focuses on understanding and implementing different cache management strategies and analysing their performance using hit ratios, cache misses, and visual comparisons.

## About the Project

Cache memory plays an important role in computer systems by storing frequently or recently accessed data to reduce access time.

Different cache replacement algorithms use different strategies to decide which item should be removed when the cache becomes full.

This project simulates and compares five cache algorithms:

- FIFO (First In First Out)
- LRU (Least Recently Used)
- LFU (Least Frequently Used)
- MRU (Most Recently Used)
- Direct Mapped Cache

The simulator allows users to experiment with different cache sizes and memory access sequences to observe how each algorithm performs.

## Features

- Implementation of five cache algorithms.
- User-defined cache size.
- Multiple memory access sequence options:
  - Default demonstration sequence
  - Cyclic sequence
  - Repeated pattern
  - Custom sequence
- Calculation of cache hits and misses.
- Hit ratio and miss ratio analysis.
- Comparison of algorithm performance across different cache sizes.
- Execution-time measurement using decorators.
- Frequency analysis of memory access sequences.
- Data analysis using Pandas.
- Visual dashboard generation using Matplotlib.
- Unit testing using Python's unittest framework.

## Algorithms Implemented

| Algorithm | Working Principle |
|---|---|
| FIFO | Removes the item that entered the cache first. |
| LRU | Removes the least recently accessed item. |
| LFU | Removes the least frequently accessed item. |
| MRU | Removes the most recently accessed item. |
| Direct Mapped | Maps each memory item to a fixed cache slot using modulo indexing. |

**Note:** LFU uses FIFO ordering to break ties between items having the same frequency.

## Visualizations

The project generates a dashboard containing four visualizations:

1. **Hit Ratio vs Cache Size:** Compares how cache performance changes as cache capacity increases.
2. **Hits vs Misses:** Compares the number of successful and unsuccessful cache accesses for each algorithm.
3. **Hit Ratio Heatmap:** Provides a visual comparison of hit ratios across algorithms and cache sizes.
4. **Best Algorithm Distribution:** Shows how frequently each algorithm achieves the highest hit ratio across the tested cache sizes.

### Sample Dashboard

![Cache Simulation Dashboard](screenshots/cache_dashboard.png)

## Technologies Used

- Python
- NumPy
- Pandas
- Matplotlib
- Python Collections (`deque`, `OrderedDict`, `Counter`, `defaultdict`)
- Unittest

## Project Structure

```text
Cache-Simulation-Analyser/
│
├── screenshots/
│   └── cache_dashboard.png
│
├── cache_base.py
├── fifo_cache.py
├── lru_cache.py
├── lfu_cache.py
├── mru_cache.py
├── direct_mapped_cache.py
├── main.py
├── utils.py
├── visualizer.py
├── tests.py
│
├── requirements.txt
├── README.md
├── LICENSE
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Cache-Simulation-Analyser.git
```

### 2. Navigate to the project directory

```bash
cd Cache-Simulation-Analyser
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the simulator

```bash
python main.py
```

Follow the interactive instructions to select the cache size and memory access sequence.

## Running Tests

Run the unit tests using:

```bash
python tests.py
```

Or use pytest:

```bash
python -m pytest tests.py -v
```

## Learning Outcomes

Through this project, I explored:

- Object-Oriented Programming in Python.
- Implementation of different cache replacement strategies.
- Data structures such as queues, dictionaries, and ordered dictionaries.
- Performance analysis using hit and miss ratios.
- Python decorators and exception handling.
- Data analysis and visualization.
- Writing and executing unit tests.

## Project Information

**Project Type:** First-Year Academic Course Project

**Domain:** Data Structures and Algorithms / Python Programming

**License:** MIT License

Developed as part of my first-year coursework under the guidance of my professor.
