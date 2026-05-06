#!/bin/bash

## Basics
#SBATCH -t 00:05:00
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

cat $0

module purge
module load buildtool-easybuild/.5.1.1-hpce5ba34320  
module load GCC/13.2.0
module load OpenMPI/4.1.6
module load Python/3.11.5
module load SciPy-bundle/2023.11
module load mpi4py/3.1.5

mpprun -q  python3 hello_mpi.py
