from mpi4py import MPI
import numpy as np
import column_tools as ct

my_comm = MPI.COMM_WORLD

size = my_comm.Get_size()
rank = my_comm.Get_rank()

dim, grid_rows, grid_cols = ct.read_input(my_comm, rank, size)

if rank == 0:
    print (dim, grid_rows, grid_cols)

mat_loc = ct.create_local_matrix(dim, grid_rows, grid_cols, rank)

# create column communicators
colour = rank%grid_cols
column_com = my_comm.Split(colour)

# crate row communicators
colour = rank//grid_cols
row_com = my_comm.Split(colour)

local_sum = np.sum(mat_loc, axis=0)
column_sum = column_com.reduce(local_sum,  op=MPI.SUM, root=0)

# the partial results are known on the rank 0 of each column communicator, we now need
# to assemble the results in the grid row 0 of the procesor grid
if column_com.Get_rank() == 0:
    sum_buffer = row_com.gather(column_sum, root=0)
    if row_com.Get_rank() == 0:
        print("sum_buffer:", sum_buffer)
        global_sum = sum_buffer[0]
        for i in range(1, len(sum_buffer)):
            global_sum = np.append(global_sum,sum_buffer[i])
        print("Global partial sum:", global_sum)

# The above code for assembling the sum_buffer into global_sum can be avoided by using Gather instead of gather
        
#    global_sum = np.empty(dim)
#    row_com.Gather(column_sum, global_sum, root=0)
#    if row_com.Get_rank() == 0:
#        print("Global partial sum:", global_sum)
