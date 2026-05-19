from gauss_func import gauss
from integration2D_func import integration2D
from pi_square_func import pi_calc
from mpi4py import MPI

my_comm = MPI.COMM_WORLD

size = my_comm.Get_size()
rank = my_comm.Get_rank()

if size < 3:
    print("We have {} ranks and require at least three ranks!".format(size))
    print("Aborting execution!")
    MPI.COMM_WORLD.Abort(1)

start_time = MPI.Wtime()

match rank:
    case 0:
        pi_calc()
    case 1:
        integration2D(10000)
    case 2:
        gauss()

end_time = MPI.Wtime()

time_taken = end_time - start_time

print("I am rank: {} out of {} and took {:.2f} seconds".format(rank, 
size, time_taken))
