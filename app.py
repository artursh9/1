import streamlit as st
import os
import time
from orchestrator.run_orchestrator import create_task

st.set_page_config(layout="wide", page_title="AI Document Automator Professional")

st.title("🏭 AI Document Automator Professional")
st.write("Професійна система автоматизації технологічних інструкцій")

# Створюємо три колонки
col1, col2, col3 = st.columns([2, 2, 1])

with col1:
    st.header("📋 Метадані документа")
    
    # Форма метаданих
    with st.form("document_metadata"):
        product_name = st.text_input("Назва виробу:", 
                                   value="Антена логоперіодична 700-900 МГц")
        product_code = st.text_input("Артикул виробу:", 
                                   value="[835]")
        document_code = st.text_input("Шифр документа:", 
                                    value="ТІ-А10-308")
        
        col_meta1, col_meta2 = st.columns(2)
        with col_meta1:
            developer = st.text_input("Розробник:", value="Кравченко")
            approver = st.text_input("Затвердив:", value="Вощенко")
        with col_meta2:
            checker = st.text_input("Перевірив:", value="WARBIRDS")
            tech_lead = st.text_input("Головний технолог:", value="Єрмак")
        
        quality_director = st.text_input("Директор з якості:", value="Миронченко")
        estimated_time = st.number_input("Очікуваний час виконання (хв):", 
                                       min_value=1, value=120)
        copy_number = st.text_input("Номер примірника:", value="1")
        
        metadata_submitted = st.form_submit_button("💾 Зберегти метадані", type="primary")

with col2:
    st.header("📝 Вхідні дані")
    
    # Текстовий ввід
    raw_text_input = st.text_area("Технологічні нотатки:", 
                                height=200, 
                                value="Відрізати пилою торцювальною дві заготовки по 545 мм та одну заготовку 150 мм від профіля алюмінієвого 15×15 мм [881]")
    
    # Завантаження зображень
    uploaded_files = st.file_uploader("Завантажте фото процесу:", 
                                    type=["jpg", "png", "jpeg"], 
                                    accept_multiple_files=True)
    
    if uploaded_files:
        st.write(f"Завантажено {len(uploaded_files)} зображень:")
        for idx, file in enumerate(uploaded_files):
            st.write(f"• {file.name}")
    
    # Кнопка генерації
    generate_button = st.button("🚀 Згенерувати технологічну інструкцію", 
                              type="primary", 
                              use_container_width=True)

with col3:
    st.header("📊 Статистика")
    
    # Статистика документів
    data_files = [f for f in os.listdir("data") if f.startswith("final_document")]
    st.metric("Створено документів", len(data_files))
    
    if data_files:
        st.write("**Останні документи:**")
        for doc in sorted(data_files)[-3:]:
            st.write(f"• {doc}")
    
    # Показуємо метадані якщо введені
    if metadata_submitted:
        st.success("✅ Метадані збережено")
        st.write("**Поточний документ:**")
        st.write(f"📄 {product_name}")
        st.write(f"🔖 {document_code}")
        st.write(f"👤 {developer}")

# Логіка обробки
if generate_button:
    if not raw_text_input:
        st.error("❌ Введіть технологічні нотатки")
    elif not metadata_submitted:
        st.error("❌ Спочатку збережіть метадані документа")
    else:
        with st.spinner("🏭 Створюю професійну технологічну інструкцію..."):
            # Унікальний ID завдання
            task_id = f"task_{int(time.time())}"
            
            # Збереження зображень
            image_paths = []
            if uploaded_files:
                for idx, uploaded_file in enumerate(uploaded_files):
                    image_path = os.path.join("data", f"{task_id}_image_{idx+1}_{uploaded_file.name}")
                    with open(image_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    image_paths.append(image_path)
            
            # Підготовка метаданих
            metadata = {
                "product_name": product_name,
                "product_code": product_code,
                "document_code": document_code,
                "developer": developer,
                "checker": checker,
                "tech_lead": tech_lead,
                "quality_director": quality_director,
                "approver": approver,
                "estimated_time": estimated_time,
                "copy_number": copy_number,
                "creation_date": time.strftime("%Y-%m-%d")
            }
            
            # Відправка завдання
            create_task(task_id, raw_text_input, image_paths, metadata)
            
            st.success(f"✅ Завдання {task_id} успішно відправлено на обробку!")
            st.info("📁 Готовий документ з'явиться у папці `data`")
            st.info("🔍 Процес обробки можна відстежити в терміналі Docker")

# Додаткова інформація
st.markdown("---")
col_info1, col_info2, col_info3 = st.columns(3)

with col_info1:
    st.write("**🎯 Переваги системи:**")
    st.write("• Економія часу: з 45 хв до 3-5 хв")
    st.write("• Професійне форматування")
    st.write("• Автоматична структуризація")

with col_info2:
    st.write("**🔧 Підтримувані формати:**")
    st.write("• Зображення: JPG, PNG")
    st.write("• Розпізнавання тексту")
    st.write("• Семантичний аналіз")

with col_info3:
    st.write("**📋 Результат:**")
    st.write("• Word документ (.docx)")
    st.write("• Корпоративний стиль")
    st.write("• Повна документація")