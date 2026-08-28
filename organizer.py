import os, shutil
path = r"C:\Users\Admin\Documents\file_organizer"
folder_names = ["text_files","document_files", "presentation_files"]
for loops  in range(len(folder_names)):
    folder_path = os.path.join(path, folder_names[loops])
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
