from IPython.display import display
from qiskit import QuantumCircuit, QuantumRegister
from qiskit.quantum_info import Statevector

X = QuantumRegister(1,"X")
Y = QuantumRegister(1,"Y")


etats = [Statevector([0,0]),Statevector([0,1]),Statevector([1,0]),Statevector([1,1])]


circuit1 =  QuantumCircuit(X,Y)
display(circuit1.draw("text"))


circuit2 = QuantumCircuit(X,Y)
circuit2.x(Y)
display(circuit2.draw("text"))


circuit3 = QuantumCircuit(X,Y)
circuit3.cx(X,Y)
circuit3.x(Y)
display(circuit3.draw("text"))


circuit4 = QuantumCircuit(X,Y)
circuit4.x(X)
circuit4.cx(X,Y)
circuit4.x(X)
display(circuit4.draw("text"))

for i in etats:
    print("Vecteur " + str(i.draw("text")) )
    ia = i.evolve(circuit1)
    print(" Par le circuit 1 : " )
    display(ia.draw("text"))

    ib = i.evolve(circuit2)
    print(" Par le circuit 2 : ")
    display(ib.draw("text"))

    ic = i.evolve(circuit3)
    print(" Par le circuit 2 : ")
    display(ic.draw("text"))

    ie = i.evolve(circuit4)
    print(" Par le circuit 4 : ")
    display(ie.draw("text"))



