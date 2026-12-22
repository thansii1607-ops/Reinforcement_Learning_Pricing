from market_simulator import MarketSimulator


class PricingEnvironment:

    def __init__(self):

        self.simulator = MarketSimulator()

        self.fee_actions = [
            0, 10, 20, 30, 40, 50
        ]

        self.n_actions = len(self.fee_actions)

        self.last_action_a = 2
        self.last_action_b = 2

    def reset(self):

        self.last_action_a = 2
        self.last_action_b = 2

        state_a = (
            self.last_action_a,
            self.last_action_b
        )

        state_b = (
            self.last_action_b,
            self.last_action_a
        )

        return state_a, state_b

    def step(self, action_a, action_b):

        fee_a = self.fee_actions[action_a]

        fee_b = self.fee_actions[action_b]

        results = self.simulator.simulate_market(
            fee_a,
            fee_b
        )

        reward_a = results["profit_a"] / 1000

        reward_b = results["profit_b"] / 1000

        self.last_action_a = action_a

        self.last_action_b = action_b

        next_state_a = (
            action_a,
            action_b
        )

        next_state_b = (
            action_b,
            action_a
        )

        return (
            next_state_a,
            next_state_b,
            reward_a,
            reward_b,
            results
        )