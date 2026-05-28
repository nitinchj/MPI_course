from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD

if comm.rank == 0:
    data = np.arange(4.)
    reqs = []
    for i in range(1, comm.size):
        reqs.append(comm.Isend(data, dest=i, tag=i))
    for req in reqs:
        req.wait()
        print(f"Process {comm.rank} sent data:", data)
else:
    data = np.empty(4)
    req = comm.Irecv(data, source=0, tag=comm.rank)
    req.wait()
    print(f"Process {comm.rank} received data:", data)
