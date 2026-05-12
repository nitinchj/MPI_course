program taskfarm

  use mpi
  use integration2d_mod
  use gauss2d_mod
  use pi_mod

  Implicit none

  Integer :: world_size, world_rank
  Integer :: my_world, ierr

  Double precision:: start_time, end_time

  Call MPI_Init(ierr)

  my_world = MPI_COMM_WORLD

  Call MPI_Comm_size(my_world, world_size, ierr)
  Call MPI_Comm_rank(my_world, world_rank, ierr)

  if ( world_size .lt. 3) then
     print *, "We have ", world_size, " ranks and require at least three ranks!"
     Call MPI_Abort(MPI_COMM_WORLD, 1, ierr)
  endif

  start_time = MPI_Wtime()

  select case (world_rank)
  case (0)
     call pi()
  case (1)
     call integration2d(20000)
  case (3)
     call gauss2d()
  end select
  
  end_time = MPI_Wtime()
     
  print *,"I am rank ", world_rank," out of", world_size, "and took", &
       end_time-start_time, "seconds!"
 
  Call MPI_Finalize(ierr)
end program taskfarm

