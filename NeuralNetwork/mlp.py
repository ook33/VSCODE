
import random
from NeuralNetwork.neuron import sigmoid


class MLP:

    def __init__(self, layers, learning_rate=0.5):

        self.layers = layers
        self.learning_rate = learning_rate

        # Initialize weights and biases
        self.weights = []
        self.biases = []

        for i in range(len(layers) - 1):

            layer_weights = [
                [random.uniform(-1, 1) for _ in range(layers[i])]
                for _ in range(layers[i + 1])
            ]

            layer_biases = [
                random.uniform(-1, 1)
                for _ in range(layers[i + 1])
            ]

            self.weights.append(layer_weights)
            self.biases.append(layer_biases)

    # Forward propagation
    def forward(self, inputs):

        activations = [inputs]

        for layer_weights, layer_biases in zip(
            self.weights, self.biases
        ):

            layer_output = []

            for weights, bias in zip(
                layer_weights, layer_biases
            ):

                output = sigmoid(
                    sum(a * w for a, w in zip(activations[-1], weights))
                    + bias
                )

                layer_output.append(output)

            activations.append(layer_output)

        return activations

    # Backpropagation
    def backward(self, activations, expected):

        deltas = [None] * len(self.weights)

        # Calculate output layer errors
        output = activations[-1]

        deltas[-1] = [
            (actual - target) * actual * (1 - actual)
            for actual, target in zip(output, expected)
        ]

        # Calculate hidden layer errors
        for layer in range(len(self.weights) - 2, -1, -1):

            deltas[layer] = []

            for neuron_index, activation in enumerate(
                activations[layer + 1]
            ):

                error = sum(
                    self.weights[layer + 1][next_index][neuron_index]
                    * deltas[layer + 1][next_index]
                    for next_index in range(len(deltas[layer + 1]))
                )

                deltas[layer].append(
                    error * activation * (1 - activation)
                )

        # Update weights and biases
        for layer in range(len(self.weights)):

            for neuron_index in range(len(self.weights[layer])):

                for input_index in range(len(activations[layer])):

                    self.weights[layer][neuron_index][input_index] -= (
                        self.learning_rate
                        * deltas[layer][neuron_index]
                        * activations[layer][input_index]
                    )

                self.biases[layer][neuron_index] -= (
                    self.learning_rate * deltas[layer][neuron_index]
                )

    # Training
    def train(self, training_data, epochs=10000):

        for epoch in range(epochs):

            random.shuffle(training_data)

            total_loss = 0

            for inputs, expected in training_data:

                activations = self.forward(inputs)

                # Mean squared error
                total_loss += sum(
                    (target - actual) ** 2
                    for actual, target in zip(
                        activations[-1], expected
                    )
                ) / len(expected)

                self.backward(activations, expected)

            if (epoch + 1) % 1000 == 0:
                average_loss = total_loss / len(training_data)

                print(
                    f"Epoch {epoch + 1}/{epochs} "
                    f"- Loss: {average_loss:.6f}"
                )

    # Prediction
    def predict(self, inputs):

        return self.forward(inputs)[-1]
