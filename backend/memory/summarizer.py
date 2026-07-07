import google.generativeai as genai

class ConnversationSummarizer:
    def __init__(self):
        self.model = genai.GenerativeModel("gemini-2.5-flash")
    
    def summarize(self, history):
        
        text = "\n".join(
            f"{m['sender']}: {m['message']}"
            for m in history
        )

        prompt = f"""
You are an expert context-extraction engine. Your task is to analyze the following conversation and extract key psychological, emotional, and behavioral data to be stored in a user profile memory.

Focus exclusively on capturing enduring traits, significant current states, and actionable context. Completely ignore transient small talk, greetings, and conversational filler.

Extract the information into a strict JSON format using the following keys. Be concise. If there is no relevant data for a category in the conversation, return an empty list.

Required JSON Structure:
{{
  "worries": ["List of specific anxieties, stressors, or concerns"],
  "core_emotions": ["Predominant emotional states displayed (e.g., overwhelmed, optimistic)"],
  "goals": ["Short-term and long-term objectives the user is aiming for"],
  "recurring_problems": ["Obstacles, blockers, or patterns of difficulty"],
  "personality_traits": ["Observed characteristics (e.g., highly analytical, empathetic, impatient)"],
  "preferences": ["Explicit likes, dislikes, or preferred ways of interacting/working"]
}}

Conversation:
{text}

Output strictly valid JSON and nothing else:
"""

        response = self.model.generate_content(prompt)

        return response.text