import os
from google.oauth2 import service_account
from googleapiclient.discovery import build

SCOPES = ['https://www.googleapis.com/auth/drive.readonly']
SERVICE_ACCOUNT_FILE = 'service_account.json'

def get_drive_service():
    # Find the project root (3 levels up from this file)
    current_dir = os.path.dirname(os.path.abspath(__file__))
    project_root = os.path.dirname(os.path.dirname(os.path.dirname(current_dir)))
    
    file_path = os.path.join(project_root, 'credentials', SERVICE_ACCOUNT_FILE)

    if not os.path.exists(file_path):
        # Fallback to backend root for flexibility
        backend_root = os.path.dirname(os.path.dirname(current_dir))
        file_path = os.path.join(backend_root, SERVICE_ACCOUNT_FILE)

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"{SERVICE_ACCOUNT_FILE} not found in expected locations.")
    
    creds = service_account.Credentials.from_service_account_file(
        file_path, scopes=SCOPES)
    return build('drive', 'v3', credentials=creds)

def search_files(query):
    """
    Search for files using the Google Drive API q parameter.
    Example query: "name contains 'Report'"
    """
    service = get_drive_service()
    try:
        results = service.files().list(
            q=query,
            pageSize=10,
            fields="nextPageToken, files(id, name, mimeType, modifiedTime)"
        ).execute()
        return results.get('files', [])
    except Exception as e:
        print(f"Error searching files: {e}")
        return []
