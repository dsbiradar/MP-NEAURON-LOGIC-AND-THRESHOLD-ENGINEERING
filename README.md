🧠 MP Neuron Logic & Threshold Engineering

Design and Implementation of Logic Gates Using McCulloch–Pitts Artificial Neurons

"Python" (https://img.shields.io/badge/Python-3.x-blue?style=for-the-badge&logo=python)
"NNDL" (https://img.shields.io/badge/Neural_Networks-Deep_Learning-purple?style=for-the-badge)

A Python-based implementation of basic logic gates using artificial neurons.

---

📌 1. About the Project

The McCulloch–Pitts (MP) neuron is one of the earliest mathematical models of an artificial neuron. It receives binary inputs, calculates a weighted sum and compares it with a threshold to produce a binary output (0 or 1).

This project demonstrates the implementation of AND, OR, NAND, NOR, NOT and XOR logic gates using MP neurons.

🎯 2. Objectives

- Understand the working principle of an MP neuron.
- Process binary inputs using weights and threshold values.
- Implement basic logic gates using artificial neurons.
- Construct XOR using a multi-neuron network.
- Generate and verify truth tables.

⚙️ 3. Working Principle

The neuron calculates the weighted sum:

S = Σ(wᵢ × xᵢ)

Threshold activation:

- Output = 1 when S ≥ θ
- Output = 0 when S < θ

Where:

- xᵢ = Binary input
- wᵢ = Input weight
- S = Weighted sum
- θ = Threshold
- y = Binary output
- 🧩 4. Logic Gates Implemented

Logic Gate| Weights| Threshold
AND| (1, 1)| 2
OR| (1, 1)| 1
NAND| (-1, -1)| -1
NOR| (-1, -1)| 0
NOT| (-1)| 0
XOR| Multi-neuron network| —

🔀 XOR Implementation

XOR is implemented using three neuron operations:

1. Hidden neuron 1 calculates OR(A, B).
2. Hidden neuron 2 calculates NAND(A, B).
3. Output neuron calculates AND of both hidden outputs.

📊 5. Truth Table

A| B| AND| OR| NAND| NOR| XOR
0| 0| 0| 0| 1| 1| 0
0| 1| 0| 1| 1| 0| 1
1| 0| 0| 1| 1| 0| 1
1| 1| 1| 1| 0| 0| 0

🛠️ 6. Technologies Used

- Python 3
- itertools module
- McCulloch–Pitts Artificial Neuron Model
- Neural Networks and Deep Learning Concepts

📁 7. Project Structure

project/
├── main.py
├── README.md
├── requirements.txt
└── docs/
    └── nndl_dhaneshwari_report.docx

▶️ 8. How to Run

Step 1: Install Python 3.

Step 2: Clone the repository.

git clone https://github.com/dsbiradar/MP-NEURON-LOGIC-AND-THRESHOLD-ENGINEERING.git

Step 3: Open the project folder in VS Code.

Step 4: Run the program.

python main.py
✅ 9. Model Verification

The program checks the output of each logic gate against its expected truth table.

- All four input combinations are tested for each two-input gate.
- Each correctly configured gate should produce 4/4 matching cases.
- The NOT gate is tested with both binary input values.

🌱 10. Learning Outcomes

- Understand how artificial neurons make binary decisions.
- Learn the importance of weights and threshold values.
- Understand linearly separable and non-linearly separable functions.
- Learn why XOR requires multiple neurons.
- Gain practical experience in Python programming.

🔮 11. Future Scope

- Develop an interactive interface to change weights and thresholds.
- Visualize neuron decision regions.
- Compare MP neurons with trainable perceptrons.
- Extend the implementation to additional logic functions.

📚 12. References

1. W. S. McCulloch and W. Pitts, A Logical Calculus of the Ideas Immanent in Nervous Activity, 1943.
2. F. Rosenblatt, The Perceptron: A Probabilistic Model for Information Storage and Organization in the Brain, 1958.
3. S. Haykin, Neural Networks and Learning Machines, 3rd Edition, Pearson, 2009.
4. I. Goodfellow, Y. Bengio and A. Courville, Deep Learning, MIT Press, 2016.

---

👩‍💻 13. Project Contributors

Name| USN
Chaitanya| SW23CSE032
Dhaneshwari| SW23CSE036
Divyarani| SW23CSE037

Course: Neural Networks and Deep Learning

Course Code: 22CS73 / 22CSL78

Department: Computer Science & Engineering

University: Sharnbasva University, Kalaburagi

Academic Year: 2026–2027

---

<div align="center">⭐ Thank You for Visiting Our Project!

Learning Artificial Intelligence Through Basic Neural Models.

</div>
