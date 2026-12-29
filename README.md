# RAM History Benchmark

A Python command-line program that explores computer main memory from 1953 magnetic-core memory to JEDEC DDR5-4800.

## About

This is a learning project. It uses a small built-in dataset of memory milestones, compares theoretical single-channel bandwidth across eras, estimates stream time for a given data size, and includes a 5-question quiz. Bandwidth figures are theoretical peaks, not measured hardware results.

## Features

- Timeline of 9 memory milestones, from MIT Whirlwind magnetic-core memory (1953) and the Intel 1103 DRAM (1970) through PC100 SDRAM and DDR1 through DDR5.
- Side-by-side comparison of two generations by year, voltage, and theoretical single-channel peak bandwidth.
- Stream-time table for a data size in MB at each era's theoretical peak bandwidth.
- 5-question multiple-choice quiz on RAM history and specs.
- Interactive menu, or the same actions through command-line flags.
- Unit tests for the dataset and bandwidth formula.

## How to run

Python 3.10 or newer. Standard library only.

Interactive menu:

```bash
python3 ram_history.py
```

Command-line flags:

```bash
python3 ram_history.py --timeline
python3 ram_history.py --compare ddr-400 ddr5-4800
python3 ram_history.py --transfer 1000
python3 ram_history.py --quiz
```

Tests:

```bash
python3 -m unittest test_ram_history.py
```

## Example output

```text
$ python3 ram_history.py --compare ddr-400 ddr5-4800

=== Comparing DDR SDRAM (DDR-400 / PC-3200) (2003) vs DDR5 SDRAM (DDR5-4800 / PC5-38400) (2021) ===
Years apart: 18 years
- DDR SDRAM (DDR-400 / PC-3200): 3.20 GB/s (3,200 MB/s) | Voltage: 2.5 V / 2.6 V
- DDR5 SDRAM (DDR5-4800 / PC5-38400): 38.40 GB/s (38,400 MB/s) | Voltage: 1.1 V
Peak bandwidth ratio: ddr5-4800 is 12.0x faster than ddr-400.
```

```text
$ python3 ram_history.py --transfer 1000

=== Theoretical Time to Stream 1,000.0 MB (Single Channel) ===
Year   Key          Peak Bandwidth             Theoretical Time  
------------------------------------------------------------------
1953   core-1953    0.4 MB/s                   41m 40.0s         
1970   intel-1103   0.4 MB/s                   41m 40.0s         
1987   simm-fpm     25.0 MB/s                  40.00 s           
1998   pc100        800.0 MB/s                 1.25 s            
2003   ddr-400      3.20 GB/s (3,200 MB/s)     312.50 ms         
2004   ddr2-800     6.40 GB/s (6,400 MB/s)     156.25 ms         
2007   ddr3-1600    12.80 GB/s (12,800 MB/s)   78.12 ms          
2014   ddr4-3200    25.60 GB/s (25,600 MB/s)   39.06 ms          
2021   ddr5-4800    38.40 GB/s (38,400 MB/s)   26.04 ms          
```

## Built with

- Python 3
- Standard library (`argparse`, `dataclasses`, `unittest`)

---

[gabed5303-ops](https://github.com/gabed5303-ops)
