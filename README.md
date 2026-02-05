# Volleyball Service Performance Analysis 🏐

## Overview
This project applies mathematical modeling and physics to optimize volleyball service strategies. It combines **Newtonian mechanics** to model ball trajectory and **Markov Chains** to analyze player reception probabilities.

The goal is to identify the opponent's "weakest link" in reception and calculate the optimal service trajectory to target that zone.

**Context:** Originally developed as a CPGE project (TIPE), applied to real match data (Japan vs. Brazil, 2019 World Cup).

## Features
* **Trajectory Simulation:** Models the ball's path considering gravity, initial velocity, angle, and air friction ($F = -Kv^2$).
* **Reception Modeling:** Uses **Markov Chains** and probabilistic graphs to simulate the receiver's positioning and movement.
* **Weakness Detection:** Algorithmic identification of the zone with the lowest reception probability after $n$ exchanges.
* **Visualization:** Generates transition graphs (NetworkX) and trajectory plots (Matplotlib).

## Technologies
* **Language:** Python 3
* **Libraries:** `numpy` (matrix calculations), `matplotlib` (plotting), `networkx` (graph theory).

## Mathematical Models
### 1. Ball Trajectory
The motion is described by the fundamental dynamic equation:
$$z(t) = -\frac{1}{2}gt^2 + V_0 \sin(\alpha)t + h$$
Including air resistance constraints to ensure the ball lands within the court boundaries ($9m$).

### 2. Markov Chain for Reception
We define a stochastic matrix $T$ where each element $P_{ij}$ represents the probability of transition between reception states. The state distribution after $n$ steps is calculated using Chapman-Kolmogorov relations:
$$V_n = V_0 \times T^n$$

## Getting Started

### Prerequisites
```bash
pip install -r requirements.txt
Run the following scripts to generate simulations and graphs:
python src/trajectory_model.py
python src/markov_chain.py
python src/graph_visualization.py
```
## Results
The analysis of the Japan vs. Brazil match revealed that specific zones (e.g., to the right of Player L) presented statistically significant weaknesses in reception coverage, validating the theoretical model against real match statistics.

## Author
Yassine Salim - Engineering Student at ENSEEIHT (Computer Science & Telecommunications)
