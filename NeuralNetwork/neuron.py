import math


def sigmoid(x):
    return 1 / (1 + math.exp(-x))


def neuron(inputs, weights, bias):
    weighted_sum = sum(
        i * w for i, w in zip(inputs, weights)
    ) + bias
    return sigmoid(weighted_sum)
