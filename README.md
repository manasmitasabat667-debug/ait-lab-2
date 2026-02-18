# Manasmita Sabat - Portfolio Website

A dynamic portfolio website featuring a dashboard interface and an AI-powered chat assistant.

## Features
- **Dashboard Interface**: Displays resume data (Profile, Education, Skills, Projects) in a clean, modern layout.
- **AI Chat Assistant**: Uses Groq API (Llama 3 model) to answer questions about the portfolio owner based on the resume data.

## Local Setup

1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd portfolio
    ```

2.  **Create a virtual environment (optional but recommended):**
    ```bash
    python -m venv venv
    # Windows
    venv\Scripts\activate
    # macOS/Linux
    source venv/bin/activate
    ```

3.  **Install dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

4.  **Set up environment variables:**
    - Create a `.env` file in the root directory.
    - Add your Groq API key:
      ```
      GROQ_API_KEY=your_groq_api_key_here
      ```

5.  **Run the application:**
    ```bash
    python app.py
    ```
    Access the site at `http://127.0.0.1:5000`.

## Deployment on Render

1.  Create a new **Web Service** on Render.
2.  Connect your GitHub repository.
3.  Use the following settings:
    - **Runtime**: Python 3
    - **Build Command**: `pip install -r requirements.txt`
    - **Start Command**: `gunicorn app:app`
4.  Add your **Environment Variables** in the Render dashboard:
    - Key: `GROQ_API_KEY`
    - Value: `your_actual_api_key`
    - Key: `PYTHON_VERSION` (optional, e.g., `3.11.0`)
