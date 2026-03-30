#%%
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.visualization import plot_histogram, array_to_latex
from qiskit.result import marginal_distribution
from qiskit.circuit.library import UGate
from math import pi
import random
from qiskit_aer import AerSimulator
# %%

d = random.choice(['0', '1'])
c = random.choice(['0', '1'])
print(c, " ", d, "\n")

#%%

ebit1 = QuantumRegister(1, "A")
ebit2 = QuantumRegister(1, "B")

protocol = QuantumCircuit(ebit1, ebit2)

#setting up the entangled state
protocol.h(ebit1)
protocol.cx(ebit1, ebit2)
protocol.barrier()

#Alice's actions

#transforms the entangled state in one of the four bell states

if d == '1':
    protocol.z(ebit1)
if c == '1':
    protocol.x(ebit1)
protocol.barrier()

#Bob's actions

#Bob discriminates among the four bell states
protocol.cx(ebit1, ebit2)
protocol.h(ebit1)
protocol.measure_all()

display(protocol.draw(output = "mpl"))
# %%

results = AerSimulator().run(protocol).result()
statistics = results.get_counts()
display(plot_histogram(statistics))
# %%
