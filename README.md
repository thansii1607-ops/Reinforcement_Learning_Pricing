# Reinforcement Learning-Based Competitive Pricing Optimization

## Overview

This project focuses on optimizing delivery fee strategies using Reinforcement Learning. It simulates two competing food delivery platforms and helps them learn profitable pricing strategies through repeated market interactions.

The system uses the Q-Learning algorithm to analyze customer demand, revenue, and profit under different delivery fee combinations.

## Features

- Simulates two competing food delivery platforms.
- Supports multiple delivery fee strategies.
- Calculates customer demand based on pricing.
- Simulates market revenue and profit.
- Uses Q-Learning for pricing optimization.
- Compares platform performance.
- Visualizes rewards and profits using graphs.

## Technologies Used

- Python
- NumPy
- Matplotlib
- Reinforcement Learning
- Q-Learning

## Project Structure

- `demand_model.py` – Customer demand calculation.
- `environment.py` – Competitive pricing environment.
- `evaluation.py` – Performance evaluation.
- `main.py` – Main execution file.
- `market_simulator.py` – Market simulation.
- `q_learning.py` – Reinforcement Learning algorithm.
- `requirements.txt` – Required libraries.
- `visualization.py` – Performance visualization.

## How to Run

```bash
pip install -r requirements.txt
python main.py
```

## Outcome

The project evaluates how two competing platforms learn delivery fee strategies and compares their customer demand, revenue, and profitability.

## Conclusion

This project demonstrates the use of Reinforcement Learning in competitive pricing optimization and intelligent business decision-making.
