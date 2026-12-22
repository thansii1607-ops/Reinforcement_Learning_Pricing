from demand_model import DemandModel


class MarketSimulator:

    def __init__(self):

        self.demand_model = DemandModel(
            market_size=10000
        )

        self.delivery_cost = 25

    def simulate_market(self, fee_a, fee_b):

        demand_a, demand_b, outside = (
            self.demand_model.calculate_demand(
                fee_a,
                fee_b
            )
        )

        revenue_a = fee_a * demand_a

        revenue_b = fee_b * demand_b

        profit_a = (
            fee_a - self.delivery_cost
        ) * demand_a

        profit_b = (
            fee_b - self.delivery_cost
        ) * demand_b

        results = {

            "fee_a": fee_a,
            "fee_b": fee_b,

            "demand_a": demand_a,
            "demand_b": demand_b,

            "outside_demand": outside,

            "revenue_a": revenue_a,
            "revenue_b": revenue_b,

            "profit_a": profit_a,
            "profit_b": profit_b

        }

        return results