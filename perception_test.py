import argparse
import csv
import os
import random
import sys
import time

def clear_screen():
    if os.name == 'nt':
        os.system('cls')
    else:
        os.system('clear')

def parse_arguments():
    parser = argparse.ArgumentParser(
        description="Lookalike Domain Perception Test"
    )
    parser.add_argument(
        "csv_file",
        help="Path to the CSV file (e.g., dnstwister_report_example.com.csv)"
    )
    parser.add_argument(
        "-w", "--wait-time",
        type=float,
        default=0.4,
        help="Time in seconds to display the domain on screen (default: 0.4)"
    )
    parser.add_argument(
        "-u", "--underline",
        choices=['y', 'n'],
        default='y',
        help="Display domain underlined (y/n, default: y)"
    )
    parser.add_argument(
        "-p", "--probability",
        type=int,
        default=30,
        help="Probability of the original domain appearing in percentage (0-100, default: 30)"
    )
    parser.add_argument(
        "-d", "--domain",
        type=str,
        default=None,
        help="Original domain name (optional; if omitted, inferred from filename dnstwister_report_<domain>.csv)"
    )

    args = parser.parse_args()

    if not (0 <= args.probability <= 100):
        parser.error("Probability (-p/--probability) must be between 0 and 100.")

    # Infer original domain from filename if not explicitly provided
    if args.domain:
        original_domain = args.domain
    else:
        basename = os.path.basename(args.csv_file)
        prefix = "dnstwister_report_"
        suffix = ".csv"
        if basename.startswith(prefix) and basename.endswith(suffix) and len(basename) > len(prefix) + len(suffix):
            original_domain = basename[len(prefix):-len(suffix)]
        else:
            parser.error(
                f"Could not infer original domain from filename '{basename}'. "
                f"Expected format 'dnstwister_report_<domain>.csv' or specify explicitly using --domain (-d)."
            )

    return args, original_domain

def main():
    args, ORIGINAL_DOMAIN = parse_arguments()

    CSV_FILENAME = args.csv_file
    WAIT_TIME = args.wait_time
    ORIGINAL_PROBABILITY = args.probability
    use_underline = (args.underline.lower() == 'y')

    lookalikes = set()

    try:
        with open(CSV_FILENAME, mode='r', encoding='utf-8') as file:
            reader = csv.DictReader(file)
            for row in reader:
                if "Domain (Unicode)" in row:
                    domain = row["Domain (Unicode)"].strip()
                    if domain:
                        lookalikes.add(domain)
    except FileNotFoundError:
        print(f"Error: File named '{CSV_FILENAME}' was not found.")
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
        sys.exit(1)

    if not lookalikes:
        print("Error: No valid data found under 'Domain (Unicode)' header in the CSV file.")
        sys.exit(1)

    lookalike_list = list(lookalikes)
    random.shuffle(lookalike_list)
    
    # Store dangerous lookalikes mistaken for original
    dangerous_lookalikes = set()

    clear_screen()
    print("=== LOOKALIKE DOMAIN TEST ===")
    print(f"Original Domain Name: {ORIGINAL_DOMAIN}")
    print(f"Original Appearance Probability: {ORIGINAL_PROBABILITY}%")
    print(f"Loaded Lookalike Domain Count: {len(lookalike_list)}")
    print(f"\nThe domain will appear on screen for only {WAIT_TIME} seconds.")
    print("Press 'q' during the test to exit and view results.")
    input("\nPress Enter to start...")

    while lookalike_list:
        is_original = random.randint(1, 100) <= ORIGINAL_PROBABILITY

        if is_original:
            display_domain = ORIGINAL_DOMAIN
            expected_ans = '1'
        else:
            display_domain = lookalike_list.pop()
            expected_ans = '2'

        clear_screen()
        print("\n" * 10)
        
        # Display centered with underline (\033[4m) or normal format depending on selection
        term_columns = os.get_terminal_size().columns
        padding = " " * ((term_columns - len(display_domain)) // 2)
        
        if use_underline:
            print(f"{padding}\033[4m{display_domain}\033[0m")
        else:
            print(f"{padding}{display_domain}")
        
        print("\n" * 10)
        
        # Flush stdout buffer to display domain instantly
        sys.stdout.flush()

        time.sleep(WAIT_TIME)

        clear_screen()
        
        print("Which domain name did you see?\n")
        print("[1] Original")
        print("[2] Lookalike")
        print("[P] Pass")
        print("[Q] Exit (End Test)\n")

        ans = input("Your choice (1/2/p/q): ").strip().lower()

        if ans == 'q':
            break

        if ans == 'p':
            print("\nPassed. (Undecided)")
            if expected_ans == '2':
                print(f"In reality, it was a LOOKALIKE domain: {display_domain}")
                lookalike_list.append(display_domain)
                random.shuffle(lookalike_list)
            else:
                print(f"In reality, it was the ORIGINAL domain: {ORIGINAL_DOMAIN}")

        elif ans == expected_ans:
            print("\nCorrect!")
        else:
            print("\nWrong choice!")
            if expected_ans == '2':
                print(f"In reality, it was a LOOKALIKE domain: {display_domain}")
                # Track lookalike domains mistaken for the original
                dangerous_lookalikes.add(display_domain)
            else:
                print(f"In reality, it was the ORIGINAL domain: {ORIGINAL_DOMAIN}")

        input("\nPress Enter for the next domain...")

    clear_screen()
    print("====================================")
    print("            TEST ENDED              ")
    print("====================================\n")
    print(f"Total undetected (mistaken for original) dangerous domains count: {len(dangerous_lookalikes)}\n")

    if dangerous_lookalikes:
        print("DANGEROUS LOOKALIKE DOMAINS:")
        print("-" * 40)
        for d in dangerous_lookalikes:
            print(f"- {d}")
    else:
        print("Great! You did not mistake any lookalike domain for the original.")

if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\nTest interrupted by user (Ctrl+C). Exiting...\n")
        sys.exit(0)
