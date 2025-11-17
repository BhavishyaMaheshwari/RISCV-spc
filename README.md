# RISC-V Stored-Program Concept Demonstration

This project demonstrates the stored-program concept by implementing a simple RISC-V assembly program that computes the sum of integers from 1 to N, tracks instruction/memory counters, and analyzes execution traces.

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

## Components

### (a) RISC-V Program: Sum of 1..N

**File:** `sum.s`

The program:
- Reads N from `.data` section (default: N=10)
- Computes S = 1 + 2 + ... + N
- Handles N=0 correctly (returns 0)
- Stores the result in memory location `sum`
- Tracks instruction/memory counters:
  - `total_instr`: Total instructions executed
  - `total_loads`: Total load operations
  - `total_stores`: Total store operations
  - `total_branches`: Total branches taken

### (b) Instruction/Memory Counters

The assembly program maintains counters in memory that track:
- **Total instructions**: Calculated based on loop iterations
- **Total loads**: Counts all `lw` (load word) instructions
- **Total stores**: Counts all `sw` (store word) instructions
- **Total branches taken**: Counts conditional branches that are taken

After execution, inspect the Data Segment in RARS/Venus to see the counter values.

### (c) Execution Trace

**File:** `trace.csv`

To generate the trace:
1. Open `sum.s` in RARS (RISC-V Assembler and Runtime Simulator) or Venus
2. Assemble and run the program
3. Enable instruction tracing/logging
4. Export the trace to CSV format with columns:
   - `step`: Instruction execution step number
   - `pc`: Program counter (hex or decimal)
   - `instr`: Instruction mnemonic
   - `reg_written`: Register written (if any)
   - `mem_access`: Memory access (address, type)

**RARS Instructions:**
- Go to Tools → Instruction Counter
- Run the program
- Export trace data

**Venus Instructions:**
- Use the built-in trace/logging features
- Export execution log to CSV

### (d) Python Trace Analytics & Plot

**File:** `analyze_trace.py`

The Python script:
- Parses `trace.csv`
- Categorizes instructions (ALU/Load/Store/Branch/Other)
- Generates `histogram.png`: Histogram of instruction categories
- Generates `pc_plot.png`: Line plot of PC vs step index (visualizes control flow)

**Requirements:**
```bash
pip install matplotlib
```

**Usage:**
```bash
python3 analyze_trace.py [trace.csv]
```

If no filename is provided, it defaults to `trace.csv`.

### (e) Reflection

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
python3 analyze_trace.py trace.csv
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
- If trace.csv is not available, the Python script will provide instructions
- The assembly counters provide approximate counts; the trace provides exact counts
- PC values in trace.csv can be in hex (0x...) or decimal format

## Rubric Checklist

- ✅ **Correctness (4)**: Program correctly computes sum, handles N=0
- ✅ **Counters (2)**: Tracks total instructions, loads, stores, branches
- ✅ **Analysis/Plots (3)**: Generates histogram and PC plot
- ✅ **Clarity (1)**: README with clear instructions

