from utils.file_utils import list_files, current_directory
from utils.system_utils import python_version, platform_info

print("Current Directory:", current_directory())

print("\nFiles:")
print(list_files())

print("\nPython Version:")
print(python_version())

print("\nPlatform:")
print(platform_info())