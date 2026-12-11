# VM RAM Checker

I built this Python capstone to help me plan virtual machines for my homelab. The program adds up the RAM required by multiple VMs and tells me how much RAM the server would have left or how much more it would need.

## How to run

On Windows, open PowerShell in the folder containing the script and run:

```powershell
uv run --locked .\VM-RAM-checker.py
```

Enter the server details, the number of VMs you want to add, and the RAM each VM needs. Enter `y` to check another server or `n` to exit.

## Example

Two VMs that need 24 GB each require 48 GB total. If the server has 40 GB, the program reports that it is 8 GB short.
