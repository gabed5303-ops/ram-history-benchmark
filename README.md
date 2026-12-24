# RAM History Benchmark

A small Python command-line program that explores the history of computer main memory (RAM) from 1953 magnetic-core memory to JEDEC DDR5-4800, compares theoretical single-channel bandwidth across eras, and includes a 5-question quiz.

## What It Does
- **Timeline (`--timeline`)**: Lists 9 major memory milestones from MIT Whirlwind's magnetic-core memory (1953) and the Intel 1103 DRAM (1970) through PC100 SDRAM and DDR1-DDR5.
- **Comparison (`--compare`)**: Compares any two memory generations by year, voltage, and theoretical single-channel peak bandwidth.
- **Stream-Time Calculator (`--transfer`)**: Estimates how long it would take to stream a given amount of data (in MB) at each era's theoretical peak bandwidth.
- **Quiz (`--quiz`)**: Runs a 5-question multiple-choice quiz on RAM history and specs.

## Requirements
- Python 3.10+ (standard library only, no external packages required).

## How to Run
Interactive menu:
```bash
python3 ram_history.py
```

Or run directly with CLI flags:
```bash
python3 ram_history.py --timeline
python3 ram_history.py --compare ddr-400 ddr5-4800
python3 ram_history.py --transfer 1000
python3 ram_history.py --quiz
```

## Run Tests
```bash
python3 -m unittest test_ram_history.py
```
