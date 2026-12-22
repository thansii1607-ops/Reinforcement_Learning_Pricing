import numpy as np


class DemandModel:

    def __init__(self, market_size=10000):

        self.market_size = market_size

        self.price_sensitivity = 0.04

        self.base_attractiveness_a = 2.0
        self.base_attractiveness_b = 2.0

    def calculate_demand(self, fee_a, fee_b):

        utility_a = (
            self.base_attractiveness_a
            - self.price_sensitivity * fee_a
        )

        utility_b = (
            self.base_attractiveness_b
            - self.price_sensitivity * fee_b
        )

        utility_outside = 0.0

        utilities = np.array([
            utility_a,
            utility_b,
            utility_outside
        ])

        exp_values = np.exp(utilities - np.max(utilities))

        probabilities = exp_values / np.sum(exp_values)

        demand_a = self.market_size * probabilities[0]

        demand_b = self.market_size * probabilities[1]

        outside_demand = self.market_size * probabilities[2]

        return demand_a, demand_b, outside_demand