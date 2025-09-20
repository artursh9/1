import json
import os
from docx import Document
from docx.shared import Inches

def format_document(data):
    task_id = data.get('taskId', 'unknown_task')
    output_docx_path = f"data/final_document_{task_id}.docx"
    print(f"--- Ядро 3: Створюю документ {output_docx_path} ---")
    
    document = Document()
    document.add_heading(data.get("documentTitle", "Без назви"), level=0)
    
    # Додаємо аналіз зображення, якщо є
    if data.get('image_analysis'):
        image_analysis = data['image_analysis']
        if image_analysis.get('semanticDescription'):
            document.add_heading("Аналіз зображення", level=1)
            document.add_paragraph(image_analysis['semanticDescription'])
        
        # Вставляємо зображення
        if data.get('image_path') and os.path.exists(data['image_path']):
            try:
                document.add_picture(data['image_path'], width=Inches(4.0))
            except Exception as e:
                print(f"Помилка вставки зображення: {e}")
    
    # Додаємо основний контент
    for section in data.get("content", []):
        document.add_heading(section.get("title", ""), level=1)
        for child in section.get("children", []):
            if child.get("type") == "paragraph":
                document.add_paragraph(child.get("text", ""))
    
    document.save(output_docx_path)
    print(f"Word-документ успішно створено: {output_docx_path}")