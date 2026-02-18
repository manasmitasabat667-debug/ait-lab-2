from flask import Flask, render_template, request, jsonify
from groq import Groq
import os

app = Flask(__name__)

from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Groq Client Setup
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# Resume Data
resume_data = {
    "profile": {
        "name": "Manasmita Sabat",
        "title": "CSE (AI & ML) Student",
        "summary": "Curious and motivated CSE (AI & ML) student eager to learn, build intelligent solutions, and gain hands-on experience through real-world projects and internships.",
        "contact": {
            "phone": "+91-8847849210",
            "email": "manasmitasabat667@gmail.com",
            "address": "Gangapur, Ganjam, Odisha, 761123",
            "linkedin": "https://www.linkedin.com/in/manasmita-sabat-92a9a2333"
        },
        "languages": ["English", "Hindi", "Native Odia"]
    },
    "education": [
        {
            "degree": "B.Tech – Computer Science Engineering(AI & ML)",
            "institution": "National Institute Of Science And Technology, Berhampur",
            "year": "2024 – 2028",
            "grade": "CGPA: 8.61/10 (first year)"
        }
    ],
    "skills": {
        "Languages": ["Python", "C", "AI/ML", "English", "Hindi", "Native Odia"],
        "Concepts": ["Data Structures & Algorithms", "OOPs", "DBMS (Basics)", "Machine Learning"],
        "Tools & Technologies": ["VS Code", "GitHub", "MySQL (Basics)", "AWS", "Gen AI"],
        "IoT & Hardware": ["Arduino", "Sensors", "Microcontrollers", "Embedded Concepts", "Edge Computing"]
    },
    "projects": [
        {
            "title": "Home Automation Using Edge Computing",
            "type": "IoT Prototype",
            "role": "Arduino programming and device control",
            "description": [
                "Programmed Arduino to control home appliances using sensor data.",
                "Implemented local (edge) processing for quick and reliable response.",
                "Integrated basic sensors and actuators for automation."
            ],
            "learnings": "Arduino programming, IoT basics, edge computing, sensor interfacing"
        }
    ],
    "certifications": [
        "Basics of IoT and Mechatronics",
        "AWS and GEN AI"
    ],
    "soft_skills": ["Fast learner", "Analytical thinking", "Teamwork", "Communication"]
}

@app.route('/')
def dashboard():
    return render_template('dashboard.html', data=resume_data)

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message')
    
    # Create system prompt context from resume data
    system_prompt = f"""
    You are an AI assistant for Manasmita Sabat's portfolio website. 
    Answer questions based ONLY on the following resume data:
    {resume_data}
    
    Keep answers concise, professional, and friendly. 
    If the answer is not in the resume data, say you don't have that information.
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "system",
                    "content": system_prompt
                },
                {
                    "role": "user",
                    "content": user_message
                }
            ],
            model="llama-3.3-70b-versatile",
        )
        response = chat_completion.choices[0].message.content
        return jsonify({"response": response})
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)
