from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD

partial = np.arange(10.) * comm.rank
print(f"Before Reduce, partial on process {comm.rank} is:", partial)

total = np.zeros_like(partial)
comm.Reduce(partial, total, op=MPI.SUM, root=0)
if comm.rank == 0:
    print(f"After Reduce, total on process {comm.rank} is:", total)
