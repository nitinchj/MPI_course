#!/bin/bash

## Basics
#SBATCH -N 1                   # number of nodes
#SBATCH --tasks-per-node=8     # number of processes per node
#SBATCH -t 00:05:00            # job-time – here 5 min

## Accounting/Reservation
#SBATCH -A naiss2026-4-66
##SBATCH --reservation=mpicourse-2026-05-20
##SBATCH --reservation=mpicourse-2026-05-21
##SBATCH --reservation=mpicourse-2026-05-27
##SBATCH --reservation=mpicourse-2026-05-28

## Output/Error files
#SBATCH -o result_mpihello_%j.out
#SBATCH -e result_mpihello_%j.out

# write this script to stdout-file - useful for scripting errors
cat $0


mpprun -q mpihello
