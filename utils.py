import google.generativeai as genai
import json
import typing_extensions as typing

def get_gemini_response(api_key, prompt, model_name="gemini-2.5-flash"):
    """
    Fetches response from Gemini model.
    """
    try:
        genai.configure(api_key=api_key)
        model = genai.GenerativeModel(model_name)
        response = model.generate_content(prompt)
        return response.text
    except Exception as e:
        return f"Error: {str(e)}"

def generate_questions_prompt(topic, question_type, difficulty, count):
    """
    Constructs the prompt for generating questions.
    """
    base_prompt = f"""
    You are an expert educator. Create {count} {difficulty} level {question_type} questions about "{topic}".
    """

    if question_type == "Multiple Choice (MCQ)":
        base_prompt += """
        Format the output as a JSON array of objects, where each object has:
        - "question": The question text
        - "options": A list of 4 options
        - "answer": The correct option
        - "explanation": A brief explanation of why the answer is correct.
        
        Do not include markdown formatting like ```json ... ```. Just return the raw JSON string.
        """
    elif question_type == "True/False":
        base_prompt += """
        Format the output as a JSON array of objects, where each object has:
        - "question": The statement
        - "answer": Boolean true or false
        - "explanation": A brief explanation.
        
        Do not include markdown formatting like ```json ... ```. Just return the raw JSON string.
        """
    else:
        base_prompt += """
        Format the output clearly with the question followed by a suggested answer key or evaluation criteria.
        """
    
    return base_prompt

def parse_json_response(response_text):
    """
    Attempts to parse JSON response from Gemini.
    Handles potential markdown code block wrapping.
    """
    try:
        clean_text = response_text.strip()
        if clean_text.startswith("```json"):
            clean_text = clean_text[7:]
        if clean_text.startswith("```"):
            clean_text = clean_text[3:]
        if clean_text.endswith("```"):
            clean_text = clean_text[:-3]
        
        return json.loads(clean_text)
    except json.JSONDecodeError:
        return None
