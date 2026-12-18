
from NeuralNetwork.mlp import MLP
from NeuralNetwork.data_loader import load_data


# Load dataset
training_data = load_data("data/training_data.csv")

# Automatically determine network dimensions
input_size = len(training_data[0][0])
output_size = len(training_data[0][1])

# Configure hidden layer
hidden_size = 4

# Create network
network = MLP(
    layers=[input_size, hidden_size, output_size],
    learning_rate=0.5
)


# Train network
print("Starting training...")

network.train(
    training_data,
    epochs=10000
)


# Test predictions
print("\nTraining results:\n")

for inputs, expected in training_data:

    prediction = network.predict(inputs)

    print(f"Inputs:     {inputs}")
    print(f"Expected:   {expected}")
    print(f"Predicted:  {[round(x, 4) for x in prediction]}")
    print("-" * 35)
