#%%
from qiskit import QuantumCircuit, QuantumRegister, ClassicalRegister
from qiskit.visualization import plot_histogram, array_to_latex
from qiskit.result import marginal_distribution
from qiskit.circuit.library import UGate
from math import pi
import random

qubit = QuantumRegister(1, "Q")

ebit1 = QuantumRegister(1, "A")
ebit2 = QuantumRegister(1, "B")

a = ClassicalRegister(1, "a")
b = ClassicalRegister(1, "b")

protocol = QuantumCircuit(qubit, ebit1, ebit2, a, b)

#Prepare the ebit

protocol.h(ebit1)
protocol.cx(ebit1, ebit2)
protocol.barrier()

#Alice's actions

protocol.cx(qubit, ebit1)
protocol.h(qubit)
protocol.barrier()

#Measuremenet
protocol.measure(ebit1, a)
protocol.measure(qubit, b)
protocol.barrier()

#Bob's actions

with protocol.if_test((a,1)):
    protocol.x(ebit2)
with protocol.if_test((b,1)):
    protocol.z(ebit2)


display(protocol.draw(output="mpl"))
# %%
#we apply a random gate to the qubit that we teleport
random_gate = UGate(
    theta = random.random() * 2 * pi,
    phi = random.random() * 2 * pi,
    lam = random.random() * 2 * pi
)

display(array_to_latex(random_gate.to_matrix()))

# %%

test = QuantumCircuit(qubit, ebit1, ebit2, a, b)

test.append(random_gate, qubit)
test.barrier()

test = test.compose(protocol)
test.barrier()

test.append(random_gate.inverse(), ebit2)
result = ClassicalRegister(1, "Result")
test.add_register(result)
test.measure(ebit2, result)

#we apply the inverse of the random gate to the ebit2(where we teleported the qubit)
display(test.draw(output = "mpl"))

# %%
from qiskit_aer import AerSimulator
result = AerSimulator().run(test).result()
statistics = result.get_counts()
display(plot_histogram(statistics))
#if we get the measurement to be always 0, it means the protocol worked
# %%
