# RISC-V Stored-Program Concept Demonstration
### CAO Assignment - ```Bhavishya Maheshwari```
This project shows the stored-program concept using a simple RISC-V assembly program. The program calculates the sum of integers from 1 to N, keeps track of different instruction and memory operation counts, and produces an execution trace that you can analyze using Python.

## Project Structure
```
.
├── sum.s              # RISC-V assembly program
├── analyze_trace.py   # Python script for trace analysis
├── trace.csv          # Execution trace (generated from RARS/Venus)
├── histogram.png      # Instruction category histogram (generated)
├── pc_plot.png        # PC vs step plot (generated)
└── README.md          # This file
```


## RISC-V Program (sum.s)

This assembly program:

- Reads **N** from the `.data` section (default: N = 10)
- Computes **1 + 2 + ... + N**
- Handles the case **N = 0** properly
- Stores the result in memory under the label `sum`
- Maintains counters in memory:
  - `total_instr` — total instructions executed
  - `total_loads` — number of `lw` instructions
  - `total_stores` — number of `sw` instructions
  - `total_branches` — number of times a branch was taken

You can check all of these in the Data Segment after the program finishes.

## Instruction & Memory Counters

The counters help you understand how the program behaves:

- **Total Instructions:** Based on loop iterations and overhead
- **Loads:** Counts each `lw`
- **Stores:** Counts each `sw`
- **Branches:** Counts each taken branch (e.g., during loops)

These can be viewed directly after running the program.

## Execution Trace (trace.csv)

To generate the trace:

1. Open `sum.s` in **RARS** or **Venus**
2. Assemble and run the program
3. Enable instruction tracing/logging
4. Export the trace as `trace.csv` with these columns:
   - `step` — execution step number
   - `pc` — program counter
   - `instr` — instruction mnemonic
   - `reg_written` — register written (if any)
   - `mem_access` — load/store details (if any)

### Using RARS
Tools → Instruction Counter → Run → Export trace

### Using Venus
Use its built-in execution logging and export options.

## Python Trace Analysis (analyze_trace.py)

The script:

- Loads the trace from `trace.csv`
- Categorizes instructions (ALU, load, store, branch, other)
- Creates two plots:
  - `histogram.png` — showing how many of each instruction category executed
  - `pc_plot.png` — showing PC changes over time (useful for visualizing loops and jumps)

### Requirements

**Requirements:**
```bash
pip install matplotlib
```

**Usage:**
```bash
python analyze_trace.py [trace.csv]
```
The stored-program concept is demonstrated through:

1. **Program as Data**: The assembly instructions are stored in memory alongside data, showing that both instructions and data share the same memory space.

2. **Sequential Execution**: The PC (Program Counter) trace shows how instructions are fetched and executed sequentially, with branches creating jumps in the control flow.

3. **Instruction Categories**: The histogram reveals the mix of instruction types (ALU operations dominate in loops, branches control flow, loads/stores access memory).

4. **ISA's Role**: The RISC-V ISA provides a simple, uniform instruction set that enables predictable execution patterns, as seen in the PC plot's regular loop structure.

## How to Run

### Step 1: Run the Assembly Program

1. Open `sum.s` in RARS or Venus
2. Assemble the program (F3 in RARS)
3. Run the program (F5 in RARS)
4. Check the Data Segment to verify:
   - `sum` contains the result (for N=10, sum should be 55)
   - Counters show instruction/memory statistics

### Step 2: Generate Trace

1. In RARS/Venus, enable instruction tracing
2. Run the program again
3. Export the trace to `trace.csv` with the required columns

### Step 3: Analyze Trace

```bash
python analyze_trace.py trace.csv
```

This will generate:
- `histogram.png`: Instruction category distribution
- `pc_plot.png`: Control flow visualization

## Testing Different Values

To test with different values of N:
1. Edit `sum.s`
2. Change the value in `.data` section: `N: .word 10` (change 10 to desired value)
3. Reassemble and run

## Expected Results

For N=10:
- **sum** = 55 (1+2+...+10)
- **total_loads** = 1 (loading N)
- **total_stores** = 1 (storing result)
- **total_branches** = 10 (loop executes 10 times)
- **total_instr** ≈ 18 + 3*N = 48 instructions

## Notes

- The trace.csv format should match: `step,pc,instr,reg_written,mem_access`
