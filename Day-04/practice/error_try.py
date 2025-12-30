def analyze_log(file_path):
    """
    Reads a log file and counts INFO, WARNING, and ERROR messages.
    Returns a dictionary with counts.
    """
    log_counts = {
        "INFO": 0,
        "WARNING": 0,
        "ERROR": 0
    }

    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

            if not lines:
                raise ValueError("Log file is empty")

            for line in lines:
                if "INFO" in line:
                    log_counts["INFO"] += 1
                elif "WARNING" in line:
                    log_counts["WARNING"] += 1
                elif "ERROR" in line:
                    log_counts["ERROR"] += 1

    except FileNotFoundError:
        print("❌ Error: Log file not found")
        return None
    except ValueError as e:
        print(f"❌ Error: {e}")
        return None

    return log_counts


def write_summary(summary, output_file):
    """Writes log summary to an output file."""
    with open(output_file, "w") as file:
        file.write("Log Analysis Summary\n")
        file.write("====================\n")
        for level, count in summary.items():
            file.write(f"{level}: {count}\n")


def main():
    log_file = "app.log"
    output_file = "log_summary.txt"

    summary = analyze_log(log_file)

    if summary:
        print("\n📊 Log Summary:")
        for level, count in summary.items():
            print(f"{level}: {count}")

        write_summary(summary, output_file)
        print(f"\n✅ Summary written to {output_file}")


if __name__ == "__main__":
    main()
