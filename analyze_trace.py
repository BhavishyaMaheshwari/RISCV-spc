#!/usr/bin/env python3
"""
RISC-V Trace Analysis Script
Parses trace.csv and generates histogram.png and pc_plot.png
"""

import csv
import sys
import os

try:
    import matplotlib.pyplot as plt
except ImportError:
    print("Error: matplotlib is not installed!")
    print("Please install it using: pip install matplotlib")
    sys.exit(1)

def parse_trace(filename):
    """Parse trace.csv and extract instruction information."""
    steps = []
    pcs = []
    instructions = []
    categories = []
    
    try:
        with open(filename, 'r') as f:
            reader = csv.DictReader(f)
            for row in reader:
                step = int(row.get('step', 0))
                pc_str = str(row.get('pc', '0')).strip()
                # Handle hex format (0x...) or decimal
                if pc_str.startswith('0x') or pc_str.startswith('0X'):
                    pc = int(pc_str, 16)
                else:
                    pc = int(pc_str)
                instr = row.get('instr', '').strip()
                
                steps.append(step)
                pcs.append(pc)
                instructions.append(instr)
                
                # Categorize instruction
                instr_lower = instr.lower()
                if any(op in instr_lower for op in ['lw', 'lb', 'lh', 'lbu', 'lhu']):
                    categories.append('Load')
                elif any(op in instr_lower for op in ['sw', 'sb', 'sh']):
                    categories.append('Store')
                elif any(op in instr_lower for op in ['beq', 'bne', 'blt', 'bge', 'bltu', 'bgeu', 'jal', 'jalr']):
                    categories.append('Branch')
                elif any(op in instr_lower for op in ['add', 'sub', 'and', 'or', 'xor', 'sll', 'srl', 'sra', 
                                                       'slt', 'sltu', 'addi', 'andi', 'ori', 'xori', 'slli', 
                                                       'srli', 'srai', 'slti', 'sltiu', 'lui', 'auipc']):
                    categories.append('ALU')
                else:
                    categories.append('Other')
    
    except FileNotFoundError:
        print(f"Error: {filename} not found!")
        print("Please generate trace.csv using RARS or Venus simulator.")
        sys.exit(1)
    except Exception as e:
        print(f"Error parsing {filename}: {e}")
        sys.exit(1)
    
    return steps, pcs, instructions, categories

def generate_histogram(categories, output_file='histogram.png'):
    """Generate histogram of instruction categories."""
    from collections import Counter
    
    category_counts = Counter(categories)
    
    plt.figure(figsize=(10, 6))
    categories_list = list(category_counts.keys())
    counts_list = list(category_counts.values())
    
    bars = plt.bar(categories_list, counts_list, color=['#3498db', '#e74c3c', '#2ecc71', '#f39c12', '#9b59b6'])
    plt.xlabel('Instruction Category', fontsize=12)
    plt.ylabel('Count', fontsize=12)
    plt.title('Histogram of Instruction Categories', fontsize=14, fontweight='bold')
    plt.grid(axis='y', alpha=0.3)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                f'{int(height)}',
                ha='center', va='bottom')
    
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    print(f"Generated {output_file}")
    plt.close()

def generate_pc_plot(steps, pcs, output_file='pc_plot.png'):
    """Generate line plot of PC vs step index."""
    plt.figure(figsize=(12, 6))
    plt.plot(steps, pcs, 'b-', linewidth=1.5, alpha=0.7)
    plt.xlabel('Step Index', fontsize=12)
    plt.ylabel('Program Counter (PC)', fontsize=12)
    plt.title('Program Counter vs Step Index (Control Flow Visualization)', fontsize=14, fontweight='bold')
    plt.grid(True, alpha=0.3)
    plt.tight_layout()
    plt.savefig(output_file, dpi=150)
    print(f"Generated {output_file}")
    plt.close()

def main():
    trace_file = 'trace.csv'
    
    if len(sys.argv) > 1:
        trace_file = sys.argv[1]
    
    if not os.path.exists(trace_file):
        print(f"Error: {trace_file} not found!")
        print("\nTo generate trace.csv:")
        print("1. Open sum.s in RARS or Venus simulator")
        print("2. Run the program")
        print("3. Export execution trace to trace.csv")
        print("   Format: step,pc,instr,reg_written,mem_access")
        sys.exit(1)
    
    print(f"Parsing {trace_file}...")
    steps, pcs, instructions, categories = parse_trace(trace_file)
    
    print(f"Processed {len(steps)} instructions")
    print(f"Instruction categories: {dict(__import__('collections').Counter(categories))}")
    
    print("\nGenerating plots...")
    generate_histogram(categories, 'histogram.png')
    generate_pc_plot(steps, pcs, 'pc_plot.png')
    
    print("\nAnalysis complete!")

if __name__ == '__main__':
    main()

