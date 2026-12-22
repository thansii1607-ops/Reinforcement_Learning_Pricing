import numpy as np


class QLearningAgent:

    def __init__(
        self,
        n_actions,
        learning_rate=0.1,
        discount_factor=0.9,
        epsilon=1.0
    ):

        self.n_actions = n_actions

        self.learning_rate = learning_rate

        self.discount_factor = discount_factor

        self.epsilon = epsilon

        self.epsilon_decay = 0.995

        self.min_epsilon = 0.01

        self.q_table = np.zeros((
            n_actions * n_actions,
            n_actions
        ))

    def get_state_index(self, state):

        own_action, opponent_action = state

        return (
            own_action * self.n_actions
            + opponent_action
        )

    def choose_action(self, state, training=True):

        state_index = self.get_state_index(state)

        if training and np.random.random() < self.epsilon:

            return np.random.randint(
                self.n_actions
            )

        return int(
            np.argmax(self.q_table[state_index])
        )

    def learn(
        self,
        state,
        action,
        reward,
        next_state
    ):

        state_index = self.get_state_index(state)

        next_state_index = self.get_state_index(
            next_state
        )

        old_value = self.q_table[
            state_index,
            action
        ]

        next_max = np.max(
            self.q_table[next_state_index]
        )

        new_value = (
            reward
            + self.discount_factor * next_max
        )

        self.q_table[
            state_index,
            action
        ] += self.learning_rate * (
            new_value - old_value
        )

    def decay_epsilon(self):

        self.epsilon = max(
            self.min_epsilon,
            self.epsilon * self.epsilon_decay
        )