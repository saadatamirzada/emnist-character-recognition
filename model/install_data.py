import kagglehub
import shutil
import os

target_folder = os.path.join(os.getcwd(), 'model')

if not os.path.exists(target_folder):
    os.makedirs(target_folder)

print("downloading eminist")

downloaded_path = kagglehub.dataset_download("crawford/emnist")

print("move dataset to model folder")
files = os.listdir(downloaded_path)

for file_name in files:
    full_file_name = os.path.join(downloaded_path, file_name)
    if os.path.isfile(full_file_name):
        shutil.move(full_file_name, os.path.join(target_folder, file_name))
        print(f"Moved: {file_name}")

