import os, shutil
path = r"C:\Users\Admin\Documents\file_organizer"
folder_names = ["text_files","document_files", "presentation_files"]
for loops in range(len(folder_names)):
    folder_path = os.path.join(path , folder_names[loops])
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)
file_names = os.listdir(path)
for file in file_names:
    if ".docx" in file and not os.path.exists(os.path.join(path, "document_files/" + file)):
        shutil.move(path + "/"+ file, path +"/document_files/" + file)
    if ".pptx" in file and not os.path.exists(os.path.join(path, "presentation_files/" + file)):
        shutil.move(path + "/"+ file, path +"/presentation_files/" + file)
    if ".txt" in file and not os.path.exists(os.path.join(path, "text_files/" + file)):
        shutil.move(path + "/"+ file, path +"/text_files/" + file)