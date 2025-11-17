# RISC-V Assembly Program: Sum of 1..N
# Computes S = 1 + 2 + ... + N
# Tracks instruction/memory counters

.data
    N:          .word 10          # Input: N (change this value to test different inputs)
    sum:        .word 0           # Output: S = 1 + 2 + ... + N
    total_instr: .word 0          # Counter: total instructions executed
    total_loads: .word 0          # Counter: total loads
    total_stores: .word 0         # Counter: total stores
    total_branches: .word 0       # Counter: total branches taken

.text
    .globl main
main:
    # Initialize counters to zero
    la t4, total_instr
    sw zero, 0(t4)
    la t4, total_loads
    sw zero, 0(t4)
    la t4, total_stores
    sw zero, 0(t4)
    la t4, total_branches
    sw zero, 0(t4)
    
    # Initialize sum = 0
    la t0, sum
    sw zero, 0(t0)
    
    # Load N from memory
    la t0, N
    lw t1, 0(t0)                  # t1 = N (LOAD)
    
    # Increment load counter
    la t4, total_loads
    lw t5, 0(t4)
    addi t5, t5, 1
    sw t5, 0(t4)
    
    # Initialize loop variables
    addi t2, zero, 0              # t2 = 0 (current sum)
    addi t3, zero, 1              # t3 = 1 (loop counter i)
    
    # Check if N == 0
    beq t1, zero, done            # if N == 0, skip loop

# kya hai yaar ye loop shit aaaa
# low level itni low hai ki level hi nahi hai
# pagal hora hu mai maardo koi mujhe
loop:
    # Add i to sum: t2 = t2 + t3
    add t2, t2, t3                # sum += i
    
    # Increment i: t3 = t3 + 1
    addi t3, t3, 1
    
    # Compare i <= N: if t3 <= t1, continue loop
    ble t3, t1, loop              # if i <= N, branch to loop (BRANCH)
    
    # Branch was taken (N times), now not taken on exit
    # Count branches taken: N times (once per loop iteration)
    la t4, total_branches
    lw t5, 0(t4)
    add t5, t5, t1                # Add N (number of times branch was taken)
    sw t5, 0(t4)
    
done:
    # Store sum to memory
    la t0, sum
    sw t2, 0(t0)                  # sum = t2 (STORE)
    
    # Increment store counter
    la t4, total_stores
    lw t5, 0(t4)
    addi t5, t5, 1
    sw t5, 0(t4)
    
    # Calculate total instructions:
    # - Initialization: ~15 instructions
    # - Loop body: 3 instructions per iteration (add, addi, ble)
    # - Loop executes N times
    # - Final store: 3 instructions
    # Total ≈ 15 + 3*N + 3 = 18 + 3*N
    la t4, total_instr
    addi t5, zero, 18             # Base instructions
    addi t6, zero, 3              # Instructions per loop iteration
    mul t6, t6, t1                # 3 * N
    add t5, t5, t6                # 18 + 3*N
    sw t5, 0(t4)
    
    # Exit program
    li a7, 10                     # Exit syscall
    ecall
