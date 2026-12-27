# MP Neuron Logic & Threshold Engineering

A small Python implementation of basic logic gates using the **McCulloch–Pitts (MP) artificial neuron** model.

This project is based on the VII Semester Neural Networks and Deep Learning activity report, *“MP Neuron Logic & Threshold Engineering: Design and Implementation of AND, OR, NAND, NOR and XOR Logic Gates Using McCulloch–Pitts Artificial Neurons.”*

## Project overview

An MP neuron accepts binary inputs, calculates a weighted sum, and compares that sum with a threshold:

\[
S = \sum_i w_i x_i
\]

\[
y =
\begin{cases}
1, & S \geq \theta \\
0, & S < \theta
\end{cases}
\]

The implementation demonstrates:

- AND, OR, NAND and NOR using single threshold neurons.
- XOR using a small multi-neuron network, because XOR is not linearly separable by a single threshold neuron.
- NOT using an inhibitory (negative-weight) connection.
- Truth-table generation and verification for all two-input gates.

## Technologies used

- Python 3
- Python standard library (`itertools`)

No external packages or dataset are required.

## Project structure

```text
mp-neuron-logic-threshold-engineering/
├── main.py
├── README.md
├── requirements.txt
└── docs/
    └── nndl_divya_report.docx
```

## How to run

1. Install Python 3 if it is not already installed.
2. Download or clone this repository.
3. Open a terminal in the project folder.
4. Run:

```bash
python main.py
```

On some systems, use:

```bash
python3 main.py
```

## Neuron configurations

| Logic gate | Weights | Threshold | Design |
|---|---:|---:|---|
| AND | (1, 1) | 2 | Both inputs must be 1 |
| OR | (1, 1) | 1 | At least one input must be 1 |
| NAND | (-1, -1) | -1 | Inverted AND |
| NOR | (-1, -1) | 0 | Inverted OR |
| NOT | (-1) | 0 | Inhibitory single input |

### XOR network

XOR is implemented in two stages:

1. Hidden neuron 1 calculates `OR(A, B)`.
2. Hidden neuron 2 calculates `NAND(A, B)`.
3. The output neuron calculates `AND(hidden_1, hidden_2)`.

This produces 1 when the two input values are different.

## Expected truth table

| A | B | AND | OR | NAND | NOR | XOR |
|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 |

The program prints this table and checks each gate against its expected outputs. A correctly configured gate should pass all four input combinations.

## Scope and limitation

This is a deterministic logic demonstration. The weights and thresholds are manually selected; the program does not train a model or learn weights from a dataset. The results are truth-table verification, not accuracy measurements from a separate test dataset.

## Future scope

- Add an interactive interface for changing weights and thresholds.
- Visualize decision regions.
- Compare fixed-threshold MP neurons with trainable perceptrons.
- Extend the implementation to more logic functions and multi-input gates.

## Academic references

1. W. S. McCulloch and W. Pitts, “A logical calculus of the ideas immanent in nervous activity,” *The Bulletin of Mathematical Biophysics*, vol. 5, pp. 115–133, 1943.
2. F. Rosenblatt, “The perceptron: A probabilistic model for information storage and organization in the brain,” *Psychological Review*, vol. 65, no. 6, pp. 386–408, 1958.
3. S. Haykin, *Neural Networks and Learning Machines*, 3rd ed. Pearson, 2009.
4. I. Goodfellow, Y. Bengio, and A. Courville, *Deep Learning*. MIT Press, 2016.

## Contributors

- Chaitanya — SW23CSE032
- Dhaneshwari — SW23CSE036
- Divyarani — SW23CSE037

**Course:** Neural Networks and Deep Learning  
**Course code:** 22CS73 / 22CSL78  
**Department:** Computer Science & Engineering, Sharnbasva University, Kalaburagi  
**Academic year:** 2026–2027
