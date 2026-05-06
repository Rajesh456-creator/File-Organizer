import os
import shutil

source_folder = 'downloads'

for file in os.listdir(source_folder):
    filename, extension = os.path.splitext(file)

    extension = extension[1:]

    if extension:
        folder_path = os.path.join(source_folder, extension)

        if not os.path.exists(folder_path):
            os.makedirs(folder_path)

        shutil.move(
            os.path.join(source_folder, file),
            os.path.join(folder_path, file)
        )

print('Files organized successfully!')
