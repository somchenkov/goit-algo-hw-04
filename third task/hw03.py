import subprocess
import sys
# Instead of installing any modules manually I created a function to install it automatically
# Function to install a package using pip
def install_package(package):
    subprocess.check_call([sys.executable, "-m", "pip", "install", package])

# List of required modules. Can be extended if necessary
required_modules = [
    'colorama',
    'pathlib'
]

# Try to import each required module
for module in required_modules:
    try:
        globals()[module] = __import__(module)
    except ImportError:
        print(f"{module} module not found. Installing it...")
        install_package(module)

print("All required modules are installed and available.")

from pathlib import Path
from colorama import Fore

#function that will check if it's a directory or file. If it's directory it will make it blue, if file - yellow.
def print_tree(path, indent=0):
    if path.is_dir():
        print(Fore.BLUE + "    " * indent + path.name + "/" + Fore.RESET)
        for item in path.iterdir():
            print_tree(item, indent + 1)
    else:
        print(Fore.GREEN + "    " * indent + path.name + Fore.RESET)


#get's arg when user run's program
input_path = Path(sys.argv[1])

#check if the path exists, if it's directory, if it's file
if input_path.exists():
    if input_path.is_dir():
        directory_to_use = input_path
    else:  # It's a file
        print("The input is a file. Switching to the file parent directory.")
        directory_to_use = input_path.parent
else:
    print("Path doesn't exist")
    exit()

#run function to display directory
print_tree(directory_to_use)
exit()
