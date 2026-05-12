#include <stdio.h>
#include <mpi.h>
#include "integration2D.h"
#include "pi_square.h"
#include "gauss2d.h"

int main(int argc, char **argv)
{
  MPI_Init(&argc, &argv); // alt.: NULL,NULL
  
  int size, rank;

  // Copy the communicator
  MPI_Comm my_world = MPI_COMM_WORLD;

  MPI_Comm_size(my_world, &size);
  MPI_Comm_rank(my_world, &rank);

  // check that we have at least three cores
  if (size < 3)
    {
      printf("We have %d ranks and require at least three ranks", size);
      MPI_Abort(MPI_COMM_WORLD,1);
    }

  double start_time, end_time;

  start_time = MPI_Wtime();
  
  switch(rank)
    {
    case 0:
      pi_square();
      break;
    case 1:
      integration2d(20000);
      break;
    case 2:
      gauss2d();
      break;
    }
  end_time = MPI_Wtime();
  
  printf("I am rank %d out of %d and took %f seconds!\n", rank, size, end_time-start_time);

  MPI_Finalize();

  return 0;
}

