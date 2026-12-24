#!/usr/bin/env python3
"""RAM History Benchmark — explore computer memory milestones and compare bandwidth.

Covers main memory from MIT Whirlwind's magnetic-core memory (1953) through
JEDEC DDR5-4800 (2021), with a timeline viewer, side-by-side comparison,
theoretical data-streaming calculator, and a short multiple-choice quiz.
"""

from __future__ import annotations

import argparse
import sys
from dataclasses import dataclass
from typing import Sequence


@dataclass(frozen=True)
class MemoryMilestone:
    key: str
    name: str
    year: int
    technology: str
    voltage: str
    transfer_rate: str
    bandwidth_mb_s: float | None  # Single-channel peak theoretical MB/s (decimal, 1 GB/s = 1000 MB/s)
    typical_capacity: str
    historical_note: str


MILESTONES: tuple[MemoryMilestone, ...] = (
    MemoryMilestone(
        key="core-1953",
        name="Magnetic-Core Memory (MIT Whirlwind / IBM 704)",
        year=1953,
        technology="Ferrite magnetic cores",
        voltage="Pulse current driven",
        transfer_rate="~80-160 kHz cycle",
        bandwidth_mb_s=0.4,
        typical_capacity="2 KB-144 KB",
        historical_note=(
            "Jay Forrester's team installed magnetic-core memory in MIT's Whirlwind I "
            "in 1953, and IBM adopted it commercially in the IBM 704 (1954). It stayed "
            "the dominant main memory technology for nearly two decades."
        ),
    ),
    MemoryMilestone(
        key="intel-1103",
        name="Intel 1103 DRAM",
        year=1970,
        technology="PMOS Dynamic RAM",
        voltage="16 V",
        transfer_rate="~3.3 MHz (~300 ns access)",
        bandwidth_mb_s=0.4,
        typical_capacity="1 Kbit (128 bytes) per chip",
        historical_note=(
            "The first commercially widely available MOS DRAM chip. By 1972 it became "
            "the best-selling semiconductor memory chip in the world, accelerating the "
            "shift away from hand-woven magnetic-core memory."
        ),
    ),
    MemoryMilestone(
        key="simm-fpm",
        name="30-Pin SIMM (Fast Page Mode DRAM)",
        year=1987,
        technology="FPM DRAM (8-bit module)",
        voltage="5.0 V",
        transfer_rate="~16-25 MHz (~60-80 ns)",
        bandwidth_mb_s=25.0,
        typical_capacity="256 KB-4 MB per stick",
        historical_note=(
            "Single In-line Memory Modules simplified upgrading 386 and 486 PCs by "
            "putting multiple DRAM chips on a small removable circuit board instead "
            "of individual DIP sockets."
        ),
    ),
    MemoryMilestone(
        key="pc100",
        name="SDRAM (PC100)",
        year=1998,
        technology="Synchronous DRAM (64-bit)",
        voltage="3.3 V",
        transfer_rate="100 MT/s",
        bandwidth_mb_s=800.0,
        typical_capacity="32 MB-256 MB per DIMM",
        historical_note=(
            "Synchronized memory operations with the system bus clock (100 MHz for "
            "Intel Pentium II/III platforms), delivering 800 MB/s on a 64-bit channel."
        ),
    ),
    MemoryMilestone(
        key="ddr-400",
        name="DDR SDRAM (DDR-400 / PC-3200)",
        year=2003,
        technology="Double Data Rate SDRAM",
        voltage="2.5 V / 2.6 V",
        transfer_rate="400 MT/s (200 MHz clock)",
        bandwidth_mb_s=3200.0,
        typical_capacity="256 MB-1 GB per DIMM",
        historical_note=(
            "Transferred data on both the rising and falling edges of the clock signal, "
            "doubling throughput over single-data-rate SDRAM at the same clock speed."
        ),
    ),
    MemoryMilestone(
        key="ddr2-800",
        name="DDR2 SDRAM (DDR2-800 / PC2-6400)",
        year=2004,
        technology="DDR2 SDRAM",
        voltage="1.8 V",
        transfer_rate="800 MT/s",
        bandwidth_mb_s=6400.0,
        typical_capacity="512 MB-2 GB per DIMM",
        historical_note=(
            "Doubled the internal prefetch buffer from 2-bit to 4-bit and lowered "
            "operating voltage to 1.8 V, enabling higher bus speeds with less heat."
        ),
    ),
    MemoryMilestone(
        key="ddr3-1600",
        name="DDR3 SDRAM (DDR3-1600 / PC3-12800)",
        year=2007,
        technology="DDR3 SDRAM",
        voltage="1.5 V (1.35 V DDR3L)",
        transfer_rate="1,600 MT/s",
        bandwidth_mb_s=12800.0,
        typical_capacity="2 GB-8 GB per DIMM",
        historical_note=(
            "Expanded prefetch to 8-bit and dropped standard voltage to 1.5 V. DDR3 "
            "became one of the longest-lived PC memory standards."
        ),
    ),
    MemoryMilestone(
        key="ddr4-3200",
        name="DDR4 SDRAM (DDR4-3200 / PC4-25600)",
        year=2014,
        technology="DDR4 SDRAM",
        voltage="1.2 V",
        transfer_rate="3,200 MT/s",
        bandwidth_mb_s=25600.0,
        typical_capacity="8 GB-32 GB per DIMM",
        historical_note=(
            "Introduced bank groups and 1.2 V operation for higher density and "
            "efficiency, reaching 25.6 GB/s per channel at the JEDEC DDR4-3200 tier."
        ),
    ),
    MemoryMilestone(
        key="ddr5-4800",
        name="DDR5 SDRAM (DDR5-4800 / PC5-38400)",
        year=2021,
        technology="DDR5 SDRAM",
        voltage="1.1 V",
        transfer_rate="4,800 MT/s (base JEDEC)",
        bandwidth_mb_s=38400.0,
        typical_capacity="16 GB-64 GB per DIMM",
        historical_note=(
            "Splits each DIMM into two independent 32-bit addressable subchannels, "
            "moves power management (PMIC) onto the module, and adds on-die ECC."
        ),
    ),
)

QUIZ_QUESTIONS: tuple[tuple[str, tuple[str, str, str, str], int, str], ...] = (
    (
        "Which 1970 chip was the first commercially widely available MOS DRAM?",
        ("Intel 4004", "Intel 1103", "Motorola 6800", "Zilog Z80"),
        1,
        "The Intel 1103 (1,024-bit PMOS DRAM) launched in 1970 and helped replace magnetic-core memory.",
    ),
    (
        "What is the theoretical single-channel peak bandwidth of DDR4-3200 (64-bit bus)?",
        ("12.8 GB/s", "19.2 GB/s", "25.6 GB/s", "38.4 GB/s"),
        2,
        "3,200 MT/s x 8 bytes (64 bits) = 25,600 MB/s, or 25.6 GB/s.",
    ),
    (
        "How does DDR SDRAM double transfer rate compared to SDR SDRAM at the same clock?",
        (
            "It doubles the pin count to 128 bits",
            "It transfers data on both rising and falling clock edges",
            "It removes the refresh cycle",
            "It runs at twice the voltage",
        ),
        1,
        "DDR stands for Double Data Rate: data is transferred on both edges of each clock cycle.",
    ),
    (
        "Which computer installed MIT's pioneering magnetic-core RAM in 1953?",
        ("ENIAC", "Whirlwind I", "Altair 8800", "Apple II"),
        1,
        "Jay Forrester's team installed magnetic-core memory in MIT's Whirlwind I in 1953.",
    ),
    (
        "What standard operating voltage does JEDEC DDR5 use?",
        ("1.5 V", "1.35 V", "1.2 V", "1.1 V"),
        3,
        "DDR5 lowered nominal operating voltage to 1.1 V and moved power regulation onto the DIMM.",
    ),
)


def calculate_ddr_bandwidth_mb_s(mt_per_sec: float, channels: int = 1) -> float:
    """Compute theoretical peak bandwidth in MB/s for 64-bit (8-byte) SDRAM/DDR channels."""
    if mt_per_sec <= 0 or channels <= 0:
        raise ValueError("Transfer rate and channels must be positive.")
    return mt_per_sec * 8.0 * channels


def format_bandwidth(mb_s: float | None) -> str:
    if mb_s is None:
        return "N/A"
    if mb_s >= 1000.0:
        return f"{mb_s / 1000.0:.2f} GB/s ({mb_s:,.0f} MB/s)"
    return f"{mb_s:,.1f} MB/s"


def format_duration(seconds: float) -> str:
    if seconds < 0.001:
        return f"{seconds * 1_000_000:.1f} us"
    if seconds < 1.0:
        return f"{seconds * 1000:.2f} ms"
    if seconds < 60.0:
        return f"{seconds:.2f} s"
    minutes, rem = divmod(seconds, 60.0)
    if minutes < 60.0:
        return f"{int(minutes)}m {rem:.1f}s"
    hours, rem_m = divmod(minutes, 60.0)
    return f"{int(hours)}h {int(rem_m)}m {rem:.0f}s"


def find_milestone(query: str) -> MemoryMilestone | None:
    q = query.strip().lower()
    for m in MILESTONES:
        if m.key == q or q in m.name.lower():
            return m
    return None


def print_timeline() -> None:
    print("\n=== Computer Memory (RAM) History Timeline (1953-2021) ===\n")
    for idx, m in enumerate(MILESTONES, start=1):
        print(f"{idx}. [{m.year}] {m.name} (key: {m.key})")
        print(
            f"   Tech: {m.technology} | Voltage: {m.voltage} | "
            f"Rate: {m.transfer_rate}"
        )
        print(
            f"   Peak 1-ch Bandwidth: {format_bandwidth(m.bandwidth_mb_s)} | "
            f"Typical Size: {m.typical_capacity}"
        )
        print(f"   History: {m.historical_note}\n")


def compare_milestones(key_a: str, key_b: str) -> int:
    a = find_milestone(key_a)
    b = find_milestone(key_b)
    if a is None or b is None:
        missing = [k for k, m in ((key_a, a), (key_b, b)) if m is None]
        print(f"Could not find memory era(s): {', '.join(missing)}")
        print("Valid keys:", ", ".join(m.key for m in MILESTONES))
        return 1

    print(f"\n=== Comparing {a.name} ({a.year}) vs {b.name} ({b.year}) ===")
    print(f"Years apart: {abs(b.year - a.year)} years")
    print(f"- {a.name}: {format_bandwidth(a.bandwidth_mb_s)} | Voltage: {a.voltage}")
    print(f"- {b.name}: {format_bandwidth(b.bandwidth_mb_s)} | Voltage: {b.voltage}")

    if a.bandwidth_mb_s and b.bandwidth_mb_s:
        if b.bandwidth_mb_s >= a.bandwidth_mb_s:
            ratio = b.bandwidth_mb_s / a.bandwidth_mb_s
            print(f"Peak bandwidth ratio: {b.key} is {ratio:,.1f}x faster than {a.key}.")
        else:
            ratio = a.bandwidth_mb_s / b.bandwidth_mb_s
            print(f"Peak bandwidth ratio: {a.key} is {ratio:,.1f}x faster than {b.key}.")
    return 0


def print_transfer_table(size_mb: float) -> int:
    if size_mb <= 0:
        print("Data size must be greater than 0 MB.")
        return 1
    print(f"\n=== Theoretical Time to Stream {size_mb:,.1f} MB (Single Channel) ===")
    print(f"{'Year':<6} {'Key':<12} {'Peak Bandwidth':<26} {'Theoretical Time':<18}")
    print("-" * 66)
    for m in MILESTONES:
        if m.bandwidth_mb_s:
            seconds = size_mb / m.bandwidth_mb_s
            print(
                f"{m.year:<6} {m.key:<12} {format_bandwidth(m.bandwidth_mb_s):<26} "
                f"{format_duration(seconds):<18}"
            )
    return 0


def run_quiz() -> None:
    print("\n=== RAM History Quiz (5 Questions) ===\n")
    score = 0
    for idx, (question, choices, answer_idx, explanation) in enumerate(QUIZ_QUESTIONS, start=1):
        print(f"Q{idx}: {question}")
        for c_idx, choice in enumerate(choices, start=1):
            print(f"  {c_idx}) {choice}")
        try:
            raw = input("Your answer (1-4): ").strip()
        except EOFError:
            print("\nQuiz ended early.")
            break
        if raw.isdigit() and int(raw) - 1 == answer_idx:
            print("Correct! " + explanation + "\n")
            score += 1
        else:
            print(f"Not quite. Correct answer: {choices[answer_idx]}. {explanation}\n")
    print(f"Final score: {score}/{len(QUIZ_QUESTIONS)}")


def interactive_menu() -> None:
    while True:
        print("\n--- RAM History Benchmark ---")
        print("1) View RAM history timeline (1953-2021)")
        print("2) Compare two memory generations")
        print("3) Stream-time calculator (how fast to move N MB)")
        print("4) Take the 5-question RAM history quiz")
        print("5) Quit")
        try:
            choice = input("Choose an option (1-5): ").strip()
        except EOFError:
            break

        if choice == "1":
            print_timeline()
        elif choice == "2":
            print("Keys:", ", ".join(m.key for m in MILESTONES))
            try:
                first = input("First key (e.g. ddr-400): ").strip()
                second = input("Second key (e.g. ddr5-4800): ").strip()
            except EOFError:
                break
            compare_milestones(first, second)
        elif choice == "3":
            try:
                raw = input("Enter data size in MB (e.g. 1000 for 1 GB): ").strip()
            except EOFError:
                break
            try:
                print_transfer_table(float(raw))
            except ValueError:
                print("Please enter a valid number.")
        elif choice == "4":
            run_quiz()
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Please enter a number from 1 to 5.")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Explore computer RAM history (1953-2021) and compare memory bandwidth."
    )
    parser.add_argument("--timeline", action="store_true", help="Print the full RAM history timeline.")
    parser.add_argument(
        "--compare",
        nargs=2,
        metavar=("ERA_A", "ERA_B"),
        help="Compare two memory generations by key (e.g. --compare pc100 ddr5-4800).",
    )
    parser.add_argument(
        "--transfer",
        type=float,
        metavar="MB",
        help="Show theoretical single-channel stream time for MB of data across eras.",
    )
    parser.add_argument("--quiz", action="store_true", help="Run the 5-question RAM history quiz.")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    ran_flag = False
    exit_code = 0
    if args.timeline:
        print_timeline()
        ran_flag = True
    if args.compare:
        exit_code = compare_milestones(args.compare[0], args.compare[1])
        ran_flag = True
    if args.transfer is not None:
        exit_code = print_transfer_table(args.transfer) or exit_code
        ran_flag = True
    if args.quiz:
        run_quiz()
        ran_flag = True

    if not ran_flag:
        interactive_menu()
    return exit_code


if __name__ == "__main__":
    sys.exit(main())
