import io
import zipfile
import xml.etree.ElementTree as ET
import pandas as pd
from googleapiclient.discovery import build
from google.oauth2.credentials import Credentials
from googleapiclient.http import MediaIoBaseDownload

TOKEN_FILE = 'token.json'
FOLDER_ID = '1pXFg1jGAoDWD43o5jWoyew6u1t3TinKy'
SCOPES = ["https://www.googleapis.com/auth/drive.readonly"]
creds = Credentials.from_authorized_user_file(TOKEN_FILE, SCOPES)
service = build("drive", "v3", credentials=creds)

result = service.files().list(
    q=f"'{FOLDER_ID}' in parents", 
    fields= 'files(id, name)', 
    pageSize=1000,
    supportsAllDrives=True,
    includeItemsFromAllDrives=True).execute()

items = result.get('files', [])
rows = []
x = 0
for item in items:
    file_id = item['id']
    file_name = item['name']
    request = service.files().get_media(fileId=file_id, supportsAllDrives=True)
    file = io.BytesIO()
    downloader = MediaIoBaseDownload(file, request)
    done = False
    while not done:
        status, done = downloader.next_chunk()

    file.seek(0)
    if not zipfile.is_zipfile(file):
        print(f'{file_id} this file is not a zip file, move on')
        file.seek(0)
        start = file.read(100).decode('utf-8', errors='ignore').strip()
        file.seek(0)

        if start.startswith('<'):
            print(f"{file_id} -> XML")
        elif ',' in start:
            print(f"{file_id} -> CSV")
        else:
            print(f"{file_id} -> TXT")
        x += 1
        continue
    file.seek(0)
    
    with zipfile.ZipFile(file, 'r') as zf:
            
        for inner_name in zf.namelist():
            with zf.open(inner_name) as xml_file:
                tree = ET.parse(xml_file)
                root = tree.getroot()

                for track in root.findall(".//track"):
                    track_id = int(track.get('id'))
                    label = track.get('label')

                    for box in track.findall('box'):    
                        rows.append({
                            "file_name": file_name,
                            "track_id": track_id,
                            "label": label,
                            "frame": int(box.get("frame")),
                            "xtl": float(box.get("xtl")),
                            "ytl": float(box.get("ytl")),
                            "xbr": float(box.get("xbr")),
                            "ybr": float(box.get("ybr"))
                            })
    
print(f'Number Of Files That Did Not Work (Not ZIP FIles): {x}')

df = pd.DataFrame(rows)

df.to_parquet("df_raw.parquet", index=False)