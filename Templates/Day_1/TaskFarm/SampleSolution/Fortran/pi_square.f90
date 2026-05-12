module pi_mod

contains
  
  subroutine pi()

    implicit none

    integer, parameter :: finval = 2000000000
    double precision :: pi_square = 0.0d0
    double precision :: factor
    integer:: i
    
    do i= 1, finval
       factor = i
       pi_square = pi_square + 1.0d0/(factor * factor)
    enddo
    
    print *, 'Pi**2 =', 6.0d0 * pi_square
    
  end subroutine pi
  
end module pi_mod
