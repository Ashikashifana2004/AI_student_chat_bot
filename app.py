# app.py
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
import random
import json
from datetime import datetime
import re
import math

app = Flask(__name__)
CORS(app)

# Study tips database categorized by subjects and techniques
STUDY_TIPS = {
    "general": [
        "Use the Pomodoro Technique: 25 minutes of focused study, then a 5-minute break.",
        "Create a dedicated study space free from distractions.",
        "Get enough sleep - it's crucial for memory consolidation.",
        "Stay hydrated and take regular breaks to maintain focus.",
        "Review your notes within 24 hours of learning to improve retention by up to 60%."
    ],
    "math": [
        "Practice problems daily rather than cramming before tests.",
        "Understand concepts instead of memorizing formulas.",
        "Create formula sheets for quick reference.",
        "Work on problems step by step and check your work.",
        "Use real-world applications to make math more relatable."
    ],
    "science": [
        "Create concept maps to visualize relationships between ideas.",
        "Use flashcards for terminology and definitions.",
        "Watch educational videos to supplement textbook learning.",
        "Conduct simple experiments to understand principles practically.",
        "Form study groups to discuss and explain concepts to peers."
    ],
    "languages": [
        "Practice speaking aloud to improve pronunciation.",
        "Use language learning apps for daily practice.",
        "Watch movies or listen to music in the target language.",
        "Keep a vocabulary journal of new words learned each day.",
        "Find a language partner for conversational practice."
    ],
    "history": [
        "Create timelines to visualize historical events.",
        "Use mnemonic devices to remember dates and names.",
        "Connect historical events to current affairs for better context.",
        "Watch historical documentaries for visual learning.",
        "Create summary sheets for each historical period."
    ],
    "programming": [
        "Code every day, even if it's just for 30 minutes.",
        "Work on small projects to apply what you've learned.",
        "Read and analyze code written by experienced programmers.",
        "Use online coding platforms for practice problems.",
        "Learn to debug systematically rather than randomly changing code."
    ],
    "exam_preparation": [
        "Start preparing at least 2-3 weeks before the exam.",
        "Create a study schedule and stick to it.",
        "Take practice tests under timed conditions.",
        "Focus on weak areas but don't neglect strong ones.",
        "Get a good night's sleep before the exam day."
    ],
    "memory_techniques": [
        "Use the Feynman Technique: explain concepts in simple terms.",
        "Create acronyms or acrostics to remember lists.",
        "Use the memory palace technique for complex information.",
        "Associate new information with things you already know.",
        "Use spaced repetition software for long-term retention."
    ]
}

MOTIVATIONAL_QUOTES = [
    "Education is the most powerful weapon which you can use to change the world. - Nelson Mandela",
    "The beautiful thing about learning is that no one can take it away from you. - B.B. King",
    "Don't let what you cannot do interfere with what you can do. - John Wooden",
    "Success is the sum of small efforts, repeated day in and day out. - Robert Collier",
    "The harder you work for something, the greater you'll feel when you achieve it."
]

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/api/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '').lower()
    response = process_message(user_message)
    return jsonify({'response': response})

@app.route('/api/study-tips', methods=['GET'])
def get_study_tips():
    category = request.args.get('category', 'general')
    tips = STUDY_TIPS.get(category, STUDY_TIPS['general'])
    return jsonify({'tips': tips, 'category': category})

@app.route('/api/random-tip', methods=['GET'])
def get_random_tip():
    all_tips = []
    for category_tips in STUDY_TIPS.values():
        all_tips.extend(category_tips)
    return jsonify({'tip': random.choice(all_tips)})

@app.route('/api/motivation', methods=['GET'])
def get_motivation():
    return jsonify({'quote': random.choice(MOTIVATIONAL_QUOTES)})

@app.route('/api/categories', methods=['GET'])
def get_categories():
    return jsonify({'categories': list(STUDY_TIPS.keys())})

def process_message(message):
    # Math problem solving
    if any(word in message for word in ['solve', 'calculate', 'compute', 'what is']) or '=' in message:
        # Check for quadratic equations
        if 'x^2' in message or 'x²' in message:
            return solve_quadratic_equation(message)
        
        # Check for basic arithmetic expressions including '2+2 = ?'
        # Remove spaces and question marks
        cleaned_message = message.replace(' ', '').replace('?', '')
        # Regex to match expressions like '2+2=4' or '5*8=?'
        math_pattern = r'(\d+[\+\-\*\/]\d+)'
        math_match = re.search(math_pattern, cleaned_message)
        if math_match:
            return solve_math_expression(math_match.group(1))
    
    # Study tips related queries
    if any(word in message for word in ['study tip', 'study advice', 'how to study']):
        if 'math' in message:
            return random.choice(STUDY_TIPS['math'])
        elif 'science' in message:
            return random.choice(STUDY_TIPS['science'])
        elif any(word in message for word in ['language', 'english', 'spanish', 'french']):
            return random.choice(STUDY_TIPS['languages'])
        elif 'history' in message:
            return random.choice(STUDY_TIPS['history'])
        elif any(word in message for word in ['programming', 'coding', 'computer']):
            return random.choice(STUDY_TIPS['programming'])
        elif any(word in message for word in ['exam', 'test', 'final']):
            return random.choice(STUDY_TIPS['exam_preparation'])
        elif any(word in message for word in ['remember', 'memory', 'memorize']):
            return random.choice(STUDY_TIPS['memory_techniques'])
        else:
            return random.choice(STUDY_TIPS['general'])
    
    # Motivational queries
    elif any(word in message for word in ['motivate', 'inspire', 'quote']):
        return random.choice(MOTIVATIONAL_QUOTES)
    
    # Greetings
    elif any(word in message for word in ['hello', 'hi', 'hey']):
        return "Hello! I'm your Study Assistant Bot. I can help with study tips, motivation, and academic advice. What would you like to know?"
    
    # Default response
    else:
        return "I'm here to help with study tips and academic advice. You can ask me for study tips, motivation, or specific subject advice! I can also solve math problems like '2 + 2 = ?' or '5 * 8 = ?'."

def solve_quadratic_equation(expression):
    """Solve quadratic equations of form ax^2 + bx + c = 0"""
    try:
        # Extract coefficients using regex
        pattern = r'([+-]?\d*)x\^2\s*([+-]?\d*)x\s*([+-]?\d*)\s*=\s*0'
        match = re.search(pattern, expression.replace(' ', ''))
        
        if not match:
            return "I can only solve quadratic equations in the form ax^2 + bx + c = 0"
            
        a_str, b_str, c_str = match.groups()
        a = float(a_str) if a_str not in ['', '+', '-'] else 1.0
        a = -1.0 if a_str == '-' else a
        b = float(b_str) if b_str not in ['', '+', '-'] else 1.0
        b = -1.0 if b_str == '-' else b
        c = float(c_str) if c_str not in ['', '+', '-'] else 0.0
        c = -0.0 if c_str == '-' else c
        
        # Calculate discriminant
        discriminant = b**2 - 4*a*c
        
        if discriminant < 0:
            real_part = -b / (2*a)
            imaginary_part = math.sqrt(-discriminant) / (2*a)
            return f"The solutions are complex: {real_part} + {imaginary_part}i and {real_part} - {imaginary_part}i"
        elif discriminant == 0:
            solution = -b / (2*a)
            return f"The solution is: x = {solution}"
        else:
            solution1 = (-b + math.sqrt(discriminant)) / (2*a)
            solution2 = (-b - math.sqrt(discriminant)) / (2*a)
            return f"The solutions are: x = {solution1} and x = {solution2}"
    except Exception as e:
        return f"I couldn't solve that quadratic equation. Error: {str(e)}"

def process_message(message):
    # Math problem solving
    if any(word in message for word in ['solve', 'calculate', 'compute', 'what is']):
        # Check for quadratic equations
        if 'x^2' in message or 'x²' in message:
            return solve_quadratic_equation(message)
        
        # Check for basic arithmetic expressions
        math_pattern = r'(\d+[\+\-\*\/]\d+|\d+[\+\-\*\/]\(.*\)|\(.*\)[\+\-\*\/]\(.*\))'
        math_match = re.search(math_pattern, message)
        if math_match:
            return solve_math_expression(math_match.group(1))
    
    # Study tips related queries
    if any(word in message for word in ['study tip', 'study advice', 'how to study']):
        if 'math' in message:
            return random.choice(STUDY_TIPS['math'])
        elif 'science' in message:
            return random.choice(STUDY_TIPS['science'])
        elif any(word in message for word in ['language', 'english', 'spanish', 'french']):
            return random.choice(STUDY_TIPS['languages'])
        elif 'history' in message:
            return random.choice(STUDY_TIPS['history'])
        elif any(word in message for word in ['programming', 'coding', 'computer']):
            return random.choice(STUDY_TIPS['programming'])
        elif any(word in message for word in ['exam', 'test', 'final']):
            return random.choice(STUDY_TIPS['exam_preparation'])
        elif any(word in message for word in ['remember', 'memory', 'memorize']):
            return random.choice(STUDY_TIPS['memory_techniques'])
        else:
            return random.choice(STUDY_TIPS['general'])
    
    # Motivational queries
    elif any(word in message for word in ['motivate', 'inspire', 'quote']):
        return random.choice(MOTIVATIONAL_QUOTES)
    
    # Greetings
    elif any(word in message for word in ['hello', 'hi', 'hey']):
        return "Hello! I'm your Study Assistant Bot. I can help with study tips, motivation, and academic advice. What would you like to know?"
    
    # Default response
    else:
        return "I'm here to help with study tips and academic advice. You can ask me for study tips, motivation, or specific subject advice! I can also solve math problems like 'solve 2+2' or 'what is 5*8'."

if __name__ == '__main__':
    app.run(debug=True, port=5000)