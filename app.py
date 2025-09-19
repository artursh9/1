import streamlit as st
import os
import time
from orchestrator.run_orchestrator import create_task

st.set_page_config(layout="wide", page_title="AI Document Automator")

st.title("🤖 AI Document Automator")
st.write("Цей додаток автоматично створює технічну документацію з сирих нотаток та фотографій.")

# Створюємо дві колонки
col1, col2 = st.columns(2)

with col1:
    st.header("1. Вхідні дані")
    raw_text_input = st.text_area("Вставте сюди ваші сирі нотатки:", height=200, value="Ріжемо алюмінієвий профіль [881] на дві частини по 545 мм.")
    uploaded_file = st.file_uploader("Завантажте зображення (опціонально)", type=["jpg", "png"])

    # Кнопка для запуску процесу
    submit_button = st.button("🚀 Згенерувати документ", type="primary")

with col2:
    st.header("2. Результат")
    if submit_button:
        if not raw_text_input:
            st.error("Будь ласка, введіть текст нотаток.")
        else:
            with st.spinner("Фабрика працює... Будь ласка, зачекайте."):
                # Унікальний ID для нашого завдання
                task_id = f"task_{int(time.time())}"
                image_path = ""

                if uploaded_file is not None:
                    # Зберігаємо завантажене фото у папку data
                    image_path = os.path.join("data", uploaded_file.name)
                    with open(image_path, "wb") as f:
                        f.write(uploaded_file.getbuffer())
                    st.image(image_path, caption="Завантажене зображення", width=300)

                # Відправляємо завдання на нашу "фабрику"
                create_task(task_id, raw_text_input, image_path)

                st.success(f"Завдання {task_id} успішно відправлено на обробку! Готовий документ з'явиться у папці `data`.")
                st.info("Ви можете спостерігати за процесом у терміналі, де запущено docker-compose.")