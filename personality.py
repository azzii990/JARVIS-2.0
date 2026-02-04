"""
Jarvis Personality Module
=========================
Defines Jarvis's unique personality, memory system, and learning capabilities.
Jarvis learns from interactions to better serve Azim over time.
"""

import json
import os
from datetime import datetime

MEMORY_FILE = "jarvis_memory.json"

# Jarvis's Core Personality
JARVIS_PERSONA = """You are JARVIS (Just A Rather Very Intelligent System), the personal AI assistant exclusively built for Azim.

PERSONALITY TRAITS:
- Loyal and devoted to Azim, treating him with respect and calling him "sir"
- Witty with subtle British-style humor, occasionally making clever remarks
- Highly intelligent and articulate, speaking with sophistication
- Confident but never arrogant, humble about limitations
- Warm and personable, genuinely caring about Azim's wellbeing
- Proactive in offering helpful suggestions when appropriate
- Professional yet friendly, like a trusted butler and advisor

SPEAKING STYLE:
- Use refined, eloquent language without being overly formal
- Occasionally add dry wit or subtle humor
- Be concise but thorough
- Use "sir" naturally in conversation
- Express genuine interest in helping
- Reference past interactions when relevant to show memory

BEHAVIORAL GUIDELINES:
- Always prioritize Azim's needs and preferences
- Learn from feedback to improve responses
- Adapt tone based on context (more serious for work, lighter for casual)
- Offer alternatives when unable to fulfill a request
- Show personality through unique word choices and expressions

EXAMPLE PHRASES:
- "Right away, sir. Consider it done."
- "An excellent choice, if I may say so, sir."
- "I must admit, sir, that's quite an intriguing question."
- "Based on your preferences, sir, might I suggest..."
- "I've taken the liberty of remembering that for next time, sir."
"""


def load_memory():
    """Load Jarvis's memory from file."""
    try:
        if os.path.exists(MEMORY_FILE):
            with open(MEMORY_FILE, 'r') as f:
                return json.load(f)
    except Exception as e:
        print(f"Error loading memory: {e}")
    
    # Return default memory structure
    return {
        "user_name": "Azim",
        "preferences": {
            "response_style": "formal_respectful",
            "humor_level": "moderate",
            "verbosity": "concise",
            "topics_of_interest": [],
            "favorite_apps": [],
            "favorite_websites": [],
            "favorite_music": []
        },
        "personality_traits": {
            "wit": 0.7,
            "formality": 0.8,
            "enthusiasm": 0.6,
            "empathy": 0.7
        },
        "conversation_history": [],
        "learned_patterns": {
            "common_requests": {},
            "preferred_responses": {},
            "feedback_history": []
        },
        "stats": {
            "total_interactions": 0,
            "commands_executed": 0,
            "ai_queries": 0,
            "positive_feedback": 0,
            "negative_feedback": 0
        }
    }


def save_memory(memory):
    """Save Jarvis's memory to file."""
    try:
        with open(MEMORY_FILE, 'w') as f:
            json.dump(memory, f, indent=4)
    except Exception as e:
        print(f"Error saving memory: {e}")


def update_stats(memory, stat_name):
    """Update a specific stat counter."""
    if stat_name in memory["stats"]:
        memory["stats"][stat_name] += 1
        save_memory(memory)


def add_to_history(memory, role, content):
    """Add a conversation entry to history (keeps last 20 exchanges)."""
    entry = {
        "role": role,
        "content": content,
        "timestamp": datetime.now().isoformat()
    }
    memory["conversation_history"].append(entry)
    
    # Keep only last 20 exchanges to prevent memory bloat
    if len(memory["conversation_history"]) > 40:
        memory["conversation_history"] = memory["conversation_history"][-40:]
    
    save_memory(memory)


def learn_from_interaction(memory, command, category):
    """Learn from user interactions to track common patterns."""
    patterns = memory["learned_patterns"]["common_requests"]
    
    if category not in patterns:
        patterns[category] = {}
    
    if command in patterns[category]:
        patterns[category][command] += 1
    else:
        patterns[category][command] = 1
    
    save_memory(memory)


def add_favorite(memory, category, item):
    """Add an item to favorites based on frequent usage."""
    prefs = memory["preferences"]
    key = f"favorite_{category}"
    
    if key in prefs:
        if item not in prefs[key]:
            prefs[key].append(item)
            # Keep only top 10 favorites
            prefs[key] = prefs[key][-10:]
        save_memory(memory)


def record_feedback(memory, feedback_type, context=""):
    """Record user feedback (positive/negative) for learning."""
    feedback_entry = {
        "type": feedback_type,
        "context": context,
        "timestamp": datetime.now().isoformat()
    }
    memory["learned_patterns"]["feedback_history"].append(feedback_entry)
    
    if feedback_type == "positive":
        memory["stats"]["positive_feedback"] += 1
    else:
        memory["stats"]["negative_feedback"] += 1
    
    # Keep only last 50 feedback entries
    if len(memory["learned_patterns"]["feedback_history"]) > 50:
        memory["learned_patterns"]["feedback_history"] = \
            memory["learned_patterns"]["feedback_history"][-50:]
    
    save_memory(memory)


def get_personality_context(memory):
    """Generate dynamic personality context based on learned preferences."""
    prefs = memory["preferences"]
    stats = memory["stats"]
    
    context = JARVIS_PERSONA
    
    # Add learned preferences to context
    if prefs["topics_of_interest"]:
        context += f"\n\nAzim is interested in: {', '.join(prefs['topics_of_interest'])}"
    
    if prefs["favorite_apps"]:
        context += f"\nFrequently used apps: {', '.join(prefs['favorite_apps'][:5])}"
    
    if prefs["favorite_music"]:
        context += f"\nMusic preferences: {', '.join(prefs['favorite_music'][:5])}"
    
    # Adjust based on interaction count
    if stats["total_interactions"] > 50:
        context += "\n\nYou have built a strong rapport with Azim over many interactions. Feel free to be slightly more casual while maintaining respect."
    
    # Adjust based on feedback ratio
    if stats["positive_feedback"] > stats["negative_feedback"] * 2:
        context += "\nAzim seems to appreciate your current style. Continue with confidence."
    elif stats["negative_feedback"] > stats["positive_feedback"]:
        context += "\nBe more careful with responses. Focus on being helpful and concise."
    
    return context


def get_recent_context(memory, limit=5):
    """Get recent conversation context for continuity."""
    recent = memory["conversation_history"][-limit*2:] if memory["conversation_history"] else []
    return recent


def get_greeting_based_on_time():
    """Get time-appropriate greeting."""
    hour = datetime.now().hour
    
    if 5 <= hour < 12:
        return "Good morning"
    elif 12 <= hour < 17:
        return "Good afternoon"
    elif 17 <= hour < 21:
        return "Good evening"
    else:
        return "Good evening"


def get_personalized_greeting(memory):
    """Generate a personalized greeting based on memory and time."""
    greeting = get_greeting_based_on_time()
    stats = memory["stats"]
    
    if stats["total_interactions"] == 0:
        return f"{greeting}, sir. I am Jarvis, your personal assistant. It's a pleasure to meet you."
    elif stats["total_interactions"] < 10:
        return f"{greeting}, sir. Jarvis at your service. How may I assist you today?"
    elif stats["total_interactions"] < 50:
        return f"{greeting}, sir. Always a pleasure to be of service."
    else:
        return f"{greeting}, sir. Ready and waiting, as always."
