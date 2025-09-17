import os

def print_directory_tree(start_path, indent=""):
    for item in os.listdir(start_path):
        item_path = os.path.join(start_path, item)
        if os.path.isdir(item_path):
            print(f"{indent}📁 {item}")
            print_directory_tree(item_path, indent + "    ")
        else:
            print(f"{indent}📄 {item}")

# Change this path to the folder you want to explore
folder_path = "D:\\atakan\\eko"

print(f"Directory tree for: {folder_path}\n")
print_directory_tree(folder_path)
