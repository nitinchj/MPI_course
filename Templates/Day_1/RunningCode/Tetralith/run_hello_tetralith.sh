#!/bin/bash

## Basics
#SBATCH -N 1                   # number of nodes
#SBATCH --tasks-per-node=32    # number of processes per node
#SBATCH -t 00:05:00            # job-time – here 5 min

## Accounting/Reservation
#SBATCH -A naiss2026-4-66
##SBATCH --reservation=mpi-course-1day
##SBATCH --reservation=mpi-course-2day
##SBATCH --reservation=mpi-course-3day
##SBATCH --reservation=mpi-course-4day

## Output/Error files
#SBATCH -o result_mpihello_%j.out
#SBATCH -e result_mpihello_%j.out

# write this script to stdout-file - useful for scripting errors
cat $0


mpprun mpihello
