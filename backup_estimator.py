def ask_positive(prompt, whole=False):
    """Keep asking until the user types a number above zero."""
    while True:
        try:
            value = int(input(prompt)) if whole else float(input(prompt))
            if 0 < value < float("inf"):
                return value
        except ValueError:
            pass
        print("Invalid input. Enter a number greater than zero.")

count = ask_positive("Number of files: ", whole=True)
total_mb = 0
for i in range(1, count + 1):
    total_mb += ask_positive(f"Size of file {i} in MB: ")

storage_gb = ask_positive("Available storage in GB: ")
speed = ask_positive("Speed in Mbps: ")

storage_mb = storage_gb * 1024
seconds = total_mb * 8 / speed

print(f"Total size: {total_mb:.2f} MB")
print(f"Estimated time: {seconds:.2f} seconds")

if total_mb > storage_mb:
    print("The backup does NOT fit.")
elif storage_mb - total_mb < storage_mb * 0.10:
    print("The backup fits. Warning: less than 10% space will remain."
else:
    print("The backup fits.")
