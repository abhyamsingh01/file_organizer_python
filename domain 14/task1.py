import os
import shutil

folder_path = r'C:\Users\abhay\OneDrive\Desktop\task\domain 14'
extensions_map = {
    'Images': ['.jpg', '.jpeg', '.png', '.gif'],
    'Documents': ['.pdf', '.docx', '.txt', '.xlsx'],
    'Scripts': ['.py', '.js', '.html', '.css'],
    'Media': ['.mp4', '.mp3', '.wav']
}

def organize_files(path):
    script_name = os.path.basename(__file__)
    
    for filename in os.listdir(path):
        # Khud ko move hone se bachayein
        if filename == script_name:
            continue
            
        file_path = os.path.join(path, filename)
        
        if os.path.isfile(file_path):
            file_extension = os.path.splitext(filename)[1].lower()
            
            for folder_name, extensions in extensions_map.items():
                if file_extension in extensions:
                    target_folder = os.path.join(path, folder_name)
                    
                    if not os.path.exists(target_folder):
                        os.makedirs(target_folder)
                    
                    try:
                        shutil.move(file_path, os.path.join(target_folder, filename))
                        print(f"Moved: {filename} to {folder_name}")
                    except Exception as e:
                        print(f"Error moving {filename}: {e}")

if __name__ == "__main__":
    organize_files(folder_path)