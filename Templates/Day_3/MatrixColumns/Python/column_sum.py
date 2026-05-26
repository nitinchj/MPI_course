from mpi4py import MPI
import numpy as np
import column_tools as ct

my_comm = MPI.COMM_WORLD

size = my_comm.Get_size()
rank = my_comm.Get_rank()

# read input parameters from file
dim, grid_rows, grid_cols = ct.read_input(my_comm, rank, size)

# create the local portion of the Matrix
mat_loc = ct.create_local_matrix(dim, grid_rows, grid_cols, rank)

# your modification should be inserted here

print("Column sums: ", np.sum(mat_loc, axis=0))

