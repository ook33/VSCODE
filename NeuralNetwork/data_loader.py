
import csv


def load_data(filename):

    training_data = []

    with open(filename, "r", newline="") as file:

        reader = csv.DictReader(file)

        # Identify input and output columns
        input_columns = [
            col for col in reader.fieldnames
            if col.startswith("input")
        ]

        output_columns = [
            col for col in reader.fieldnames
            if col.startswith("output")
        ]

        if not input_columns or not output_columns:
            raise ValueError(
                "CSV must contain input and output columns"
            )

        for row in reader:

            inputs = [
                float(row[col]) for col in input_columns
            ]

            expected = [
                float(row[col]) for col in output_columns
            ]

            training_data.append((inputs, expected))

    if not training_data:
        raise ValueError("CSV contains no training examples")

    return training_data
