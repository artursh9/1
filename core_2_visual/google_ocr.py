import os
from google.cloud import documentai
from google.oauth2 import service_account
from dotenv import load_dotenv

def extract_text_from_image(image_path):
    """
    Використовує Google Document AI для вилучення тексту з зображення
    """
    load_dotenv()
    
    # Отримуємо налаштування з .env
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT_ID")
    location = os.getenv("GOOGLE_CLOUD_LOCATION", "us")  # us або eu
    processor_id = os.getenv("DOCUMENT_AI_PROCESSOR_ID")
    credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    
    if not all([project_id, processor_id, credentials_path]):
        print("❌ Відсутні налаштування Google Cloud в .env файлі")
        return None
    
    try:
        # Ініціалізуємо клієнт Document AI
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        client = documentai.DocumentProcessorServiceClient(credentials=credentials)
        
        # Формуємо повний шлях до процесора
        name = f"projects/{project_id}/locations/{location}/processors/{processor_id}"
        
        # Читаємо файл зображення
        with open(image_path, "rb") as image:
            image_content = image.read()
        
        # Створюємо запит до Document AI
        raw_document = documentai.RawDocument(
            content=image_content,
            mime_type="image/jpeg"  # Підтримує JPEG, PNG, PDF, TIFF
        )
        
        request = documentai.ProcessRequest(
            name=name,
            raw_document=raw_document
        )
        
        # Обробляємо документ
        print(f"📄 Обробляю {image_path} через Document AI...")
        result = client.process_document(request=request)
        document = result.document
        
        # Витягуємо текст
        extracted_text = document.text
        
        # Витягуємо структуровані дані (таблиці, якщо є)
        tables_data = []
        for page in document.pages:
            for table in page.tables:
                table_data = []
                for row in table.body_rows:
                    row_data = []
                    for cell in row.cells:
                        cell_text = ""
                        for segment in cell.layout.text_anchor.text_segments:
                            start_index = int(segment.start_index) if segment.start_index else 0
                            end_index = int(segment.end_index) if segment.end_index else 0
                            cell_text += document.text[start_index:end_index]
                        row_data.append(cell_text.strip())
                    table_data.append(row_data)
                tables_data.append(table_data)
        
        print(f"✅ Успішно оброблено. Знайдено {len(extracted_text)} символів")
        if tables_data:
            print(f"📊 Знайдено {len(tables_data)} таблиць")
        
        return {
            "text": extracted_text,
            "tables": tables_data,
            "confidence": "high"  # Document AI має високу точність
        }
        
    except Exception as e:
        print(f"❌ Помилка Document AI: {e}")
        return None

def extract_text_from_pdf(pdf_path):
    """
    Обробляє PDF файли через Document AI
    """
    load_dotenv()
    
    project_id = os.getenv("GOOGLE_CLOUD_PROJECT_ID")
    location = os.getenv("GOOGLE_CLOUD_LOCATION", "us")
    processor_id = os.getenv("DOCUMENT_AI_PROCESSOR_ID")
    credentials_path = os.getenv("GOOGLE_APPLICATION_CREDENTIALS")
    
    try:
        credentials = service_account.Credentials.from_service_account_file(credentials_path)
        client = documentai.DocumentProcessorServiceClient(credentials=credentials)
        
        name = f"projects/{project_id}/locations/{location}/processors/{processor_id}"
        
        # Читаємо PDF файл
        with open(pdf_path, "rb") as pdf_file:
            pdf_content = pdf_file.read()
        
        raw_document = documentai.RawDocument(
            content=pdf_content,
            mime_type="application/pdf"
        )
        
        request = documentai.ProcessRequest(
            name=name,
            raw_document=raw_document
        )
        
        print(f"📄 Обробляю PDF {pdf_path} через Document AI...")
        result = client.process_document(request=request)
        document = result.document
        
        # Витягуємо весь текст
        full_text = document.text
        
        # Структуруємо по сторінках
        pages_text = []
        for page in document.pages:
            page_text = ""
            for paragraph in page.paragraphs:
                for segment in paragraph.layout.text_anchor.text_segments:
                    start_index = int(segment.start_index) if segment.start_index else 0
                    end_index = int(segment.end_index) if segment.end_index else 0
                    page_text += document.text[start_index:end_index]
            pages_text.append(page_text)
        
        print(f"✅ PDF оброблено. {len(pages_text)} сторінок, {len(full_text)} символів")
        
        return {
            "full_text": full_text,
            "pages": pages_text,
            "page_count": len(pages_text)
        }
        
    except Exception as e:
        print(f"❌ Помилка обробки PDF: {e}")
        return None