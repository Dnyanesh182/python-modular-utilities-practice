import os

def show_current_directory():
    return os.getcwd()

def list_files():
    return os.listdir()

def create_directory(dir_name):
    if not os.path.exists(dir_name):
        os.mkdir(dir_name)
        return f"Directory '{dir_name}' created."
    else:
        return f"Directory '{dir_name}' already exists."