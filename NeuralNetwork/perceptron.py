from NeuralNetwork.neuron import neuron


class Perceptron:

    def __init__(self, weights, bias, learning_rate=0.1):
        self.weights = weights
        self.bias = bias
        self.learning_rate = learning_rate

    def predict(self, inputs):
        output = neuron(inputs, self.weights, self.bias)

        #sigmoid output into a binary prediction
        return 1 if output >= 0.5 else 0

    def train(self, inputs, expected):
        output = neuron(inputs, self.weights, self.bias)

        error = expected - output

        # Updated weights
        for i in range(len(self.weights)):
            self.weights[i] += (
                self.learning_rate * error * inputs[i]
            )

        # Updated bias
        self.bias += self.learning_rate * error

    def show_weights(self):
        print("Weights:", self.weights)
        print("Bias:", self.bias)


# Test
inputs = [1.0, 0.5, -1.5]

perceptron = Perceptron(
    weights=[0.8, -0.4, 0.3],
    bias=0.1
)

print("Initial prediction:", perceptron.predict(inputs))

#train the perceptron
expected = 1

for epoch in range(100):
    perceptron.train(inputs, expected)

print("After training:", perceptron.predict(inputs))
perceptron.show_weights()
