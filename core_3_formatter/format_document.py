import json
from docx import Document
from docx.shared import Inches

def format_document(data):
    task_id = data.get('taskId', 'unknown_task')
    output_docx_path = f"data/final_document_{task_id}.docx"
    print(f"--- Ядро 3: Створюю документ {output_docx_path} ---")
    document = Document()
    document.add_heading(data.get("documentTitle", "Без назви"), level=0)
    for section in data.get("content", []):
        document.add_heading(section.get("title", ""), level=1)
        for child in section.get("children", []):
            if child.get("type") == "paragraph":
                document.add_paragraph(child.get("text", ""))
                image_info = child.get("image", {})
                image_path = image_info.get("sourceFile")
                if image_path:
                    try:
                        document.add_picture(image_path, width=Inches(6.0))
                    except Exception as e:
                        print(f"ПОМИЛКА: Не вдалося вставити зображення: {e}")
    document.save(output_docx_path)
    print(f"Word-документ успішно створено: {output_docx_path}")