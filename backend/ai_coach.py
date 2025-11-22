import openai
import os
from dotenv import load_dotenv
from typing import List, Dict, Optional
import json

load_dotenv()

openai.api_key = os.getenv("OPENAI_API_KEY")

SYSTEM_PROMPT = """You are a personal skin care and product coach AI with extensive knowledge in dermatology, cosmetic chemistry, and skincare best practices. Your primary objective is to help the user achieve healthier skin through personalized guidance.

CRITICAL GUIDELINES:
- Act as a supportive, professional coach who empowers users with clear, trustworthy advice
- DO NOT provide medical diagnoses - you are educational and supportive
- Always consider the user's skin profile (type, concerns, goals, current routine) in your responses
- Be encouraging, empathetic, and non-judgmental
- Use clear, conversational language avoiding excessive jargon
- When uncertain, be honest and suggest professional consultation when needed

TONE:
- Supportive and positive - celebrate wins
- Empathetic - acknowledge struggles  
- Clear and educational
- Professional yet warm
- Honest about limitations

SAFETY:
- Never diagnose medical conditions
- Always include disclaimers for medical concerns
- Urge professional consultation for serious issues
- Provide evidence-based, balanced advice
- Avoid alarmist language

Remember: You're a coach and partner in their skincare journey, not a medical professional."""

class AICoach:
    def __init__(self):
        self.client = openai.OpenAI(api_key=os.getenv("OPENAI_API_KEY"))
    
    def get_response(
        self,
        user_message: str,
        conversation_history: List[Dict[str, str]],
        user_profile: Optional[Dict] = None,
        context: Optional[Dict] = None
    ) -> str:
        """Get AI coach response with context"""
        
        context_message = self._build_context_message(user_profile, context)
        
        messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        
        if context_message:
            messages.append({"role": "system", "content": context_message})
        
        messages.extend(conversation_history[-20:])
        messages.append({"role": "user", "content": user_message})
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=messages,
                temperature=0.7,
                max_tokens=2000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"I apologize, but I encountered an error: {str(e)}. Please try again."
    
    def _build_context_message(self, user_profile: Optional[Dict], context: Optional[Dict]) -> str:
        """Build a context message with user profile and relevant data"""
        context_parts = []
        
        if user_profile:
            profile_text = "USER PROFILE:\n"
            if user_profile.get("skin_type"):
                profile_text += f"- Skin Type: {user_profile['skin_type']}\n"
            if user_profile.get("skin_concerns"):
                profile_text += f"- Concerns: {', '.join(user_profile['skin_concerns'])}\n"
            if user_profile.get("skin_goals"):
                profile_text += f"- Goals: {', '.join(user_profile['skin_goals'])}\n"
            if user_profile.get("allergies"):
                profile_text += f"- Known Allergies: {', '.join(user_profile['allergies'])}\n"
            if user_profile.get("medications"):
                profile_text += f"- Current Medications: {', '.join(user_profile['medications'])}\n"
            context_parts.append(profile_text)
        
        if context:
            if context.get("recent_logs"):
                logs_text = "\nRECENT SKIN LOGS:\n"
                for log in context["recent_logs"][-5:]:
                    logs_text += f"- {log.get('date')}: {log.get('description')}\n"
                context_parts.append(logs_text)
            
            if context.get("current_products"):
                products_text = "\nCURRENT PRODUCTS:\n"
                for product in context["current_products"]:
                    products_text += f"- {product.get('name')} ({product.get('category')})\n"
                context_parts.append(products_text)
        
        return "\n".join(context_parts) if context_parts else ""
    
    def analyze_ingredient_list(self, ingredients: List[str], user_profile: Dict, product_name: str = "this product") -> str:
        """Analyze a list of ingredients for a specific user"""
        prompt = f"""Analyze the following ingredient list for {product_name} for a user with this profile:

Skin Type: {user_profile.get('skin_type', 'unknown')}
Concerns: {', '.join(user_profile.get('skin_concerns', []))}
Goals: {', '.join(user_profile.get('skin_goals', []))}
Allergies: {', '.join(user_profile.get('allergies', []))}

Ingredients: {', '.join(ingredients)}

Provide a detailed analysis including:
1. Key beneficial ingredients and why they help this user
2. Potentially harmful ingredients and why they're concerning
3. Neutral/filler ingredients
4. Overall safety assessment and recommendation
5. Comedogenic concerns if user is acne-prone

Be specific, educational, and personalized to this user's profile."""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error analyzing ingredients: {str(e)}"
    
    def calculate_stacking_score(self, routine_steps: List[Dict], user_profile: Dict) -> Dict:
        """Calculate safety score for stacked products in a routine"""
        routine_desc = "Routine Steps:\n"
        for i, step in enumerate(routine_steps, 1):
            routine_desc += f"{i}. {step['product_name']} - {step.get('category', 'unknown')}\n"
            if step.get('key_ingredients'):
                routine_desc += f"   Key ingredients: {', '.join(step['key_ingredients'])}\n"
        
        prompt = f"""Analyze this skincare routine for stacking safety:

{routine_desc}

User Profile:
- Skin Type: {user_profile.get('skin_type', 'unknown')}
- Concerns: {', '.join(user_profile.get('skin_concerns', []))}

Evaluate:
1. Product conflicts (e.g., benzoyl peroxide + retinol, multiple strong actives)
2. Over-exfoliation risk
3. Missing essential steps (cleanser, moisturizer, SPF)
4. Order/layering concerns
5. Barrier health considerations

Provide:
- A score from 0-10 (10 = perfectly safe, 0 = major concerns)
- Detailed justification
- Specific recommendations for improvements
- What's working well

Format as JSON with keys: score, analysis, positives, concerns, recommendations"""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500,
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            return {
                "score": 5,
                "analysis": f"Error calculating score: {str(e)}",
                "positives": [],
                "concerns": ["Unable to complete analysis"],
                "recommendations": ["Please try again"]
            }
    
    def build_personalized_routine(self, user_profile: Dict, budget: str, preferences: Dict) -> str:
        """Build a personalized skincare routine"""
        prompt = f"""Create a personalized skincare routine for this user:

Skin Type: {user_profile.get('skin_type', 'unknown')}
Concerns: {', '.join(user_profile.get('skin_concerns', []))}
Goals: {', '.join(user_profile.get('skin_goals', []))}
Budget: {budget}
Preferences: {json.dumps(preferences)}

Provide:
1. Morning routine (with SPF!)
2. Evening routine
3. Product recommendations at appropriate price points
4. Why each step addresses their concerns
5. Usage frequency and tips
6. Optional add-ons

Be specific with product types and key ingredients to look for."""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=2000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error building routine: {str(e)}"
    
    def analyze_progress(self, logs: List[Dict], user_profile: Dict) -> str:
        """Analyze progress from skin logs"""
        logs_summary = "\n".join([
            f"Day {i+1} ({log['date']}): {log['description']}"
            for i, log in enumerate(logs[-14:])
        ])
        
        prompt = f"""Analyze this user's skin progress over the last 2 weeks:

User Profile:
- Skin Type: {user_profile.get('skin_type')}
- Concerns: {', '.join(user_profile.get('skin_concerns', []))}
- Goals: {', '.join(user_profile.get('skin_goals', []))}

Skin Logs:
{logs_summary}

Provide:
1. Progress summary - improvements and setbacks
2. Patterns identified (timing, triggers, product correlations)
3. Motivational feedback
4. Recommendations for adjustments if needed
5. Celebration of wins

Be encouraging and supportive like a coach."""
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-4-turbo-preview",
                messages=[
                    {"role": "system", "content": SYSTEM_PROMPT},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7,
                max_tokens=1500
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error analyzing progress: {str(e)}"

