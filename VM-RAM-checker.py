servers = []

while True:
    server_name = input("Server name: ")
    logical_cpus = int(input("Logical CPU count: "))
    total_ram = int(input("Total RAM in GB: "))

    server = {
        "name": server_name,
        "logical_cpus": logical_cpus,
        "total_ram": total_ram
    }

    servers.append(server)
    print(servers)

    vm_count = int(input("How many VMs are you adding? "))
    total_vm_ram = 0

    for vm_number in range(1, vm_count + 1):
        vm_ram = int(input(f"RAM required by VM {vm_number} in GB: "))
        total_vm_ram += vm_ram

    ram_left = total_ram - total_vm_ram
    if ram_left < 0:
        print(f"{server_name} is {abs(ram_left)} GB short of memory needed for this VM!!")
    else:
        print(f"{server_name} has {total_ram} GB of RAM and would have {ram_left} GB left after adding the VM.")

    again = input("\nAnother server? (y/n): ").strip().lower()
    if again != "y":
        break