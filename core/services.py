from datetime import datetime

from core.file_manager import FileManager
from core.thumbnail import ThumbnailGenerator
from core.reader import PDFReader
from db.repository import DocumentRepository

class DocumentService:
    
    def __init__(self):
        self.file_manager = FileManager()
        self.thumbnail_generator = ThumbnailGenerator()
        self.reader = PDFReader()
        self.repo =DocumentRepository()

    def upload_document(self, uploaded_file, tags, description, lecture_date=None):

        # 1. Save file
        file_path = self.file_manager.save_file(uploaded_file)

        # 2. Generate the thumbnail
        thumbnail_path = self.thumbnail_generator.generate_thumbnail(file_path)

        # 3. Get total pages
        total_pages = self.thumbnail_generator.total_page

        # 4. Convert to images
        self.reader.convert_pdf_to_images(file_path)
        
        # 5. Create required variables
        # upload-date
        upload_date = datetime.now().strftime("%Y-%m-%d")

        # 6. Save to db
        self.repo.add_document((uploaded_file.name, file_path, thumbnail_path, tags, description, upload_date, lecture_date, total_pages))
        