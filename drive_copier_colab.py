# drive_copier_colab.py
# Google Drive Folder Copier - Colab Version

import os
import time
import re
from tqdm import tqdm
from googleapiclient.discovery import build
from google.colab import auth
import ipywidgets as widgets
from IPython.display import display

print("🔑 Authenticating Google Account...")
auth.authenticate_user()
service = build('drive', 'v3')
print("✅ Authentication successful!\n")

SOURCE_FOLDER = "https://drive.google.com/drive/folders/test_source_folder"
DEST_FOLDER   = "https://drive.google.com/drive/folders/test_destination_folder"

class DriveFolderCopier:
    def __init__(self):
        self._total_size = 0
        self.copied_count = 0
        self.skipped_count = 0
        self.folder_count = 0

    def extract_folder_id(self, url):
        match = re.search(r'[-\w]{25,}', url)
        return match.group(0) if match else None

    def get_files(self, folder_id):
        files, page_token = [], None
        while True:
            resp = service.files().list(
                q=f"'{folder_id}' in parents and trashed=false",
                fields='nextPageToken, files(id, name, mimeType, size)',
                pageToken=page_token,
                supportsAllDrives=True,
                includeItemsFromAllDrives=True
            ).execute()
            files.extend(resp.get('files', []))
            page_token = resp.get('nextPageToken', None)
            if not page_token:
                break
        return files

    def create_folder(self, parent_id, name):
        body = {'name': name, 'mimeType': 'application/vnd.google-apps.folder', 'parents': [parent_id]}
        folder = service.files().create(body=body, fields='id', supportsAllDrives=True).execute()
        self.folder_count += 1
        return folder['id']

    def copy_file(self, dest_id, file):
        if file['mimeType'] != 'application/vnd.google-apps.folder':
            service.files().copy(fileId=file['id'], body={'parents': [dest_id]}, supportsAllDrives=True).execute()
            self.copied_count += 1
        else:
            sub_id = self.create_folder(dest_id, file['name'])
            for f in self.get_files(file['id']):
                self.copy_file(sub_id, f)

    def copy_folder(self, src_url, dest_url):
        src_id = self.extract_folder_id(src_url)
        dest_id = self.extract_folder_id(dest_url)
        src_info = service.files().get(fileId=src_id, supportsAllDrives=True).execute()
        dest_sub = self.create_folder(dest_id, src_info['name'])
        children = self.get_files(src_id)
        for f in tqdm(children, desc="Copying", ncols=100):
            self.copy_file(dest_sub, f)
        print(f"✅ Done. Files: {self.copied_count}, Folders: {self.folder_count}")

copier = DriveFolderCopier()
src_box = widgets.Text(value=SOURCE_FOLDER, description="📂 Source:", layout=widgets.Layout(width='90%'))
dst_box = widgets.Text(value=DEST_FOLDER, description="📁 Destination:", layout=widgets.Layout(width='90%'))
btn = widgets.Button(description="🚀 Start Copy", button_style='success')

display(src_box, dst_box, btn)
def run_copy(b):
    copier.copy_folder(src_box.value, dst_box.value)
btn.on_click(run_copy)
