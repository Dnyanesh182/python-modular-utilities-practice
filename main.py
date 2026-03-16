from utils.utilities import show_current_directory, list_files, create_directory

print("Current Directory:", show_current_directory())

print("\nFiles in Directory:")
print(list_files())

dir_name = input("\nEnter directory name to create: ")

print(create_directory(dir_name))