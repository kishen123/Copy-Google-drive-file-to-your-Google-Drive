# drive_copier_cli.py
# Google Drive Folder Copier - CLI Version

import os, time, re, sys, pickle
from tqdm import tqdm
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/drive']

def get_service():
    creds = None
    if os.path.exists('token.pkl'):
        with open('token.pkl', 'rb') as token:
            creds = pickle.load(token)
    if not creds or not creds.valid:
        if creds and creds.expired and creds.refresh_token:
            creds.refresh(Request())
        else:
            flow = InstalledAppFlow.from_client_secrets_file('credentials.json', SCOPES)
            creds = flow.run_local_server(port=0)
        with open('token.pkl', 'wb') as token:
            pickle.dump(creds, token)
    return build('drive', 'v3', credentials=creds)

service = get_service()

class DriveFolderCopier:
    def __init__(self):
        self.copied_count = 0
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
        print(f"✅ Done. Files copied: {self.copied_count}, Folders created: {self.folder_count}")

if __name__ == "__main__":
    print("Google Drive Folder Copier - CLI Version")
    src = input("Enter SOURCE folder link: ").strip()
    dst = input("Enter DESTINATION folder link: ").strip()
    copier = DriveFolderCopier()
    copier.copy_folder(src, dst)
