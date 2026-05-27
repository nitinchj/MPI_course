import numpy as np
from mpi4py import MPI

comm = MPI.COMM_WORLD

if comm.rank == 0:
    data = np.arange(4.)
    for i in range(1, comm.size):
        comm.Send([data, 2, MPI.DOUBLE], dest=i, tag=i)
        print(f"Process {comm.rank} sent data:", data)
else:
    data = np.zeros(4)
    comm.Recv([data, 2, MPI.DOUBLE], source=0, tag=comm.rank)
    print(f"Process {comm.rank} received data:", data)
