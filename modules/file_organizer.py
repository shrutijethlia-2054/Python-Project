from modules.logger import log_event
import os
import shutil

categories = {
    "Images"    : [".jpg", ".png", ".jpeg", ".gif"],
    "Pdf Files" : [".pdf"],
    "Documents" : [".docx", ".txt", ".xlsx"],
    "Audio"     : [".mp3", ".wav"],
    "Archives"  : [".zip", ".rar", ".tar"],
}

def organize(folder_path):

    for file in os.listdir(folder_path):
        if os.path.isfile(os.path.join(folder_path, file)):
            extension = os.path.splitext(file)[1].lower()
            
            for folder_name, extensions in categories.items():
                if extension in extensions:
                    dest = os.path.join(folder_path, folder_name)  
                    if not os.path.exists(dest):                    
                        os.makedirs(dest)
                    shutil.move(os.path.join(folder_path, file),dest)
                    log_event(f"{file} successfully moved in {dest}")
                    break   

            else:
                dest = os.path.join(folder_path, "Others")
                if not os.path.exists(dest):
                    os.makedirs(dest)
                shutil.move(os.path.join(folder_path, file), dest)
                log_event(f"{file} moved to Others")                                            
            