# Create one list to hold the servers entered during this run.
servers = []

# Repeat the RAM check for each server the user enters.
while True:
    # Collect the server's name, logical CPU count, and total RAM.
    server_name = input("Server name: ")
    logical_cpus = int(input("Logical CPU count: "))
    total_ram = int(input("Total RAM in GB: "))

    # Keep this server's details together in a dictionary.
    server = {
        "name": server_name,
        "logical_cpus": logical_cpus,
        "total_ram": total_ram
    }

    # Add the server to the list and display the entries so far.
    servers.append(server)
    print(servers)

    # Ask how many VMs to check and start their RAM total at zero.
    vm_count = int(input("How many VMs are you adding? "))
    total_vm_ram = 0

    # Ask for each VM's RAM and add it to the running total.
    for vm_number in range(1, vm_count + 1):
        vm_ram = int(input(f"RAM required by VM {vm_number} in GB: "))
        total_vm_ram += vm_ram

    # After counting every VM, subtract their combined RAM from the server's RAM.
    ram_left = total_ram - total_vm_ram

    # A negative result means the VMs need more RAM than the server has.
    if ram_left < 0:
        # abs() displays the shortage as a positive number.
        print(f"{server_name}: Out of memory for these VMs. Needs {abs(ram_left)} GB more RAM.")
    else:
        # A result of zero or more means the VMs fit within the entered RAM.
        print(f"{server_name} has {total_ram} GB of RAM and would have {ram_left} GB left after adding these VMs.")

    # Start another server check if the user enters y. Otherwise, exit the loop.
    again = input("\nAnother server? (y/n): ").strip().lower()
    if again != "y":
        break