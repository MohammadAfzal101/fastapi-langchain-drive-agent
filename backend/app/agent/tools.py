from langchain.tools import tool
from ..services.drive_service import search_files

@tool
def search_drive(query: str):
    """
    Search for files in Google Drive using a query string.
    The query should follow the Google Drive API 'q' parameter syntax.
    Example: name contains 'Invoice' and mimeType = 'application/pdf'
    """
    return search_files(query)
