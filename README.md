# Local RAG System (PDF Q&A)

Полностью локальная RAG-система (Retrieval-Augmented Generation) для ответов на вопросы по PDF-документам. 
Работает **без интернета**, **без OpenAI** и **без утечки данных**, используя локальную LLM через `llama.cpp`.

## 🚀 Особенности
- **Полная приватность:** Никакие данные не отправляются в облачные API.
- **Локальная LLM:** Используется модель Qwen 1.5B, запущенная через `llama.cpp`.
- **Гибкая настройка:** Все параметры LLM (URL, модель, ключ) вынесены в `.env`.
- **Быстрый поиск:** Векторизация через TF-IDF.
- **Цитирование источников:** Модель возвращает ответ и номера страниц-источников.
- **REST API:** Интерфейс на FastAPI со встроенным Swagger UI.

## 🛠 Стек
```
- Python, FastAPI, Uvicorn
- LangChain (RetrievalQA)
- Scikit-learn (TF-IDF)
- llama.cpp + Qwen 1.5B
```
## 📂 Структура проекта
```
simple-rag-system/
├── data/
│   └── rules.pdf          # Ваш PDF-документ
├── main.py                # FastAPI приложение
├── rag_bot.py             # Логика RAG
├── requirements.txt       # Зависимости
├── .env.example           # Шаблон конфигурации
└── README.md
```
## ⚙️ Установка и запуск

### 1. Подготовка окружения
```bash
python3 -m venv .venv
source .venv/bin/activate  # Для Linux/Mac
# .venv\Scripts\activate   # Для Windows

pip install -r requirements.txt
```
### 2. Настройка конфигурации
```bash
#Скопируйте шаблон `.env.example` в `.env`:
cp .env.example .env

#Откройте `.env` и при необходимости измените настройки (например, если ваш `llama.cpp` работает на другом порту или вы используете другую модель):
LLM_BASE_URL=http://127.0.0.1:8080/v1
LLM_API_KEY=no-key-required
LLM_MODEL=qwen
```
### 3. Запуск локальной LLM (llama.cpp)
```bash
#В отдельном терминале запустите сервер `llama.cpp` с вашей моделью Qwen:
./llama-server -m /путь/к/модели/qwen1_5-1.8b-chat-q4_k_m.gguf --host 127.0.0.1 --port 8080
```
### 4. Подготовка документа
```bash
#Положите любой PDF-файл (с текстовым слоем) в папку `data/` и назовите его `rules.pdf`.
mkdir -p data
# Скопируйте ваш PDF в data/rules.pdf
```
### 5. Запуск API
```bash
uvicorn main:app --reload

#Откройте Swagger UI: **http://localhost:8000/docs**
```
## 🧪 Пример работы
```
#Отправьте POST-запрос на `/ask`:
curl -X 'POST' \
  'http://localhost:8000/ask' \
  -H 'Content-Type: application/json' \
  -d '{"question": "О чем этот документ?"}'

**Ответ сервера:**
{
  "answer": "Этот документ представляет общие условия для выплаты и обслуживания кредитных карт в банке \"Тинькофф Кредитные Системы\".",
  "sources_pages": [
    3,
    8
  ]
}```
