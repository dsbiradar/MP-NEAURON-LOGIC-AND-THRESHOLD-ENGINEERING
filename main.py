"""
MP Neuron Logic & Threshold Engineering
Implements AND, OR, NAND, NOR, XOR and NOT using McCulloch-Pitts neurons.
"""

from itertools import product


def mp_neuron(inputs, weights, threshold):
    """Return 1 when the weighted sum is >= threshold; otherwise return 0."""
    weighted_sum = sum(x * w for x, w in zip(inputs, weights))
    return int(weighted_sum >= threshold)


def and_gate(a, b):
    return mp_neuron((a, b), (1, 1), 2)


def or_gate(a, b):
    return mp_neuron((a, b), (1, 1), 1)


def nand_gate(a, b):
    # Inhibitory weights: output is 0 only when both inputs are 1.
    return mp_neuron((a, b), (-1, -1), -1)


def nor_gate(a, b):
    # Output is 1 only when both inputs are 0.
    return mp_neuron((a, b), (-1, -1), 0)


def not_gate(x):
    return mp_neuron((x,), (-1,), 0)


def xor_gate(a, b):
    """
    XOR network:
      Hidden neuron 1: OR(A, B)
      Hidden neuron 2: NAND(A, B)
      Output neuron: AND(hidden_1, hidden_2)
    """
    hidden_1 = or_gate(a, b)
    hidden_2 = nand_gate(a, b)
    return and_gate(hidden_1, hidden_2)


def display_truth_table():
    print("MP NEURON LOGIC GATES")
    print("-" * 66)
    print(f"{'A':<5}{'B':<5}{'AND':<8}{'OR':<8}{'NAND':<8}{'NOR':<8}{'XOR':<8}")
    print("-" * 66)

    for a, b in product((0, 1), repeat=2):
        print(
            f"{a:<5}{b:<5}{and_gate(a, b):<8}{or_gate(a, b):<8}"
            f"{nand_gate(a, b):<8}{nor_gate(a, b):<8}{xor_gate(a, b):<8}"
        )

    print("\nNOT gate")
    print("Input | Output")
    for x in (0, 1):
        print(f"  {x}   |   {not_gate(x)}")


def verify_gates():
    expected = {
        "AND": [0, 0, 0, 1],
        "OR":  [0, 1, 1, 1],
        "NAND": [1, 1, 1, 0],
        "NOR": [1, 0, 0, 0],
        "XOR": [0, 1, 1, 0],
    }
    gate_functions = {
        "AND": and_gate,
        "OR": or_gate,
        "NAND": nand_gate,
        "NOR": nor_gate,
        "XOR": xor_gate,
    }
    inputs = list(product((0, 1), repeat=2))

    print("\nVERIFICATION")
    for name, function in gate_functions.items():
        actual = [function(a, b) for a, b in inputs]
        passed = actual == expected[name]
        print(f"{name:<5}: {'PASS' if passed else 'FAIL'} ({sum(x == y for x, y in zip(actual, expected[name]))}/4 cases)")


if __name__ == "__main__":
    display_truth_table()
    verify_gates()
