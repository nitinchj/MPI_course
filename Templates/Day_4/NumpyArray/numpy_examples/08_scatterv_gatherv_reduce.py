from mpi4py import MPI
import numpy as np

comm = MPI.COMM_WORLD

if comm.rank == 0:
    sendbuf = np.arange(15.0)

    # count: the size of each sub-task
    base, rem = divmod(sendbuf.size, comm.size)
    count = np.full(shape=comm.size, fill_value=base)
    count[:rem] += 1

else:
    sendbuf = None  # not used but syntax error if unset

    # initialize count on worker processes
    count = np.empty(comm.size, dtype=int)

# broadcast count
comm.Bcast(count, root=0)

# initialize recvbuf on all processes
recvbuf = np.empty(count[comm.rank], dtype=float)

comm.Scatterv([sendbuf, count], recvbuf, root=0)

print(f"After Scatterv, process {comm.rank} has data:", recvbuf)

# prepare buffers for gatherv
sendbuf2 = recvbuf
recvbuf2 = np.empty(count.sum(), dtype=float)

comm.Gatherv(sendbuf2, [recvbuf2, count], root=0)

if comm.rank == 0:
    print(f"After Gatherv, process 0 has data", recvbuf2)

# calculate partial sums
partial_sum = np.array(recvbuf.sum())
print(f"Partial sum on process {comm.rank} is:", partial_sum)

total_sum = np.empty_like(partial_sum)
comm.Reduce(partial_sum, total_sum, op=MPI.SUM, root=0)

if comm.rank == 0:
    print(f"After Reduce, total sum on process 0 is:", total_sum)
