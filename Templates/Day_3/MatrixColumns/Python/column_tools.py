from mpi4py import MPI
import numpy as np

def read_input(my_comm, rank, size):
    if rank == 0:
        f = open('column_sum.in', 'r')
        dim_string  = f.readline()
        grid_string = f.readline()

        input_string = dim_string + grid_string
        
    else:
        input_string = None
        
    input_string = my_comm.bcast(input_string, root=0)
    
    values = input_string.split()

    dim = int(values[0])
    grid_row = int(values[1])
    grid_col = int(values[2])
    
    if grid_row * grid_col != size:
        print("grid dimensions", grid_row, " *", grid_col, " and communicator size", size, " do not match!")
        print("Aborting execution!")
        MPI.COMM_WORLD.Abort(1)

    return dim, grid_row, grid_col


def create_local_matrix(dim, grid_rows, grid_cols, rank):
    local_rows = dim//grid_rows
    local_cols = dim//grid_cols

    # we ensure the elements are contiguous over the rows
    a_loc = np.empty(local_rows * local_cols)
    m_loc = a_loc.reshape(local_rows, local_cols)

    start_col = rank%grid_cols * local_cols
    start_row = rank//grid_cols * local_rows
    
    for c in range(0, local_rows):
        m_loc[c, 0:local_cols] \
            = np.arange(start_col + (c + start_row)*dim, \
                        start_col + (c + start_row)*dim + local_cols)
    
    return(m_loc)
