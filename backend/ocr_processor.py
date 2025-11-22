from PIL import Image
import pytesseract
import io
from typing import List, Dict, Optional
import re

class OCRProcessor:
    """Process images to extract text (product labels, prescriptions, etc.)"""
    
    def __init__(self):
        pass
    
    def extract_text_from_image(self, image_data: bytes) -> str:
        """Extract text from an image"""
        try:
            image = Image.open(io.BytesIO(image_data))
            text = pytesseract.image_to_string(image)
            return text.strip()
        except Exception as e:
            return f"Error extracting text: {str(e)}"
    
    def parse_ingredient_list(self, text: str) -> List[str]:
        """Parse an ingredient list from extracted text"""
        ingredient_patterns = [
            r'ingredients?:?\s*(.*?)(?:directions|warning|caution|$)',
            r'inci:?\s*(.*?)(?:directions|warning|caution|$)',
        ]
        
        ingredient_text = text
        for pattern in ingredient_patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                ingredient_text = match.group(1)
                break
        
        ingredients = []
        raw_ingredients = re.split(r'[,\n]', ingredient_text)
        
        for ing in raw_ingredients:
            cleaned = ing.strip()
            cleaned = re.sub(r'\([^)]*\)', '', cleaned)
            cleaned = cleaned.strip()
            
            if cleaned and len(cleaned) > 2 and not re.match(r'^\d+$', cleaned):
                ingredients.append(cleaned)
        
        return ingredients
    
    def parse_prescription(self, text: str) -> Dict:
        """Parse prescription information from extracted text"""
        result = {
            "medication": None,
            "dosage": None,
            "instructions": None,
            "raw_text": text
        }
        
        med_patterns = [
            r'(?:rx|medication|drug)[:]\s*([A-Za-z\s]+)',
            r'^([A-Z][a-z]+(?:\s+[A-Z][a-z]+)*)',
        ]
        
        for pattern in med_patterns:
            match = re.search(pattern, text, re.MULTILINE | re.IGNORECASE)
            if match:
                result["medication"] = match.group(1).strip()
                break
        
        dosage_patterns = [
            r'(\d+\s*(?:mg|g|ml|%|mcg))',
            r'(?:dosage|dose)[:]\s*([^\n]+)',
        ]
        
        for pattern in dosage_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                result["dosage"] = match.group(1).strip()
                break
        
        instruction_patterns = [
            r'(?:directions?|instructions?|use)[:]\s*([^\n]+)',
            r'apply\s+([^\n]+)',
        ]
        
        for pattern in instruction_patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                result["instructions"] = match.group(1).strip()
                break
        
        return result
    
    def identify_document_type(self, text: str) -> str:
        """Identify what type of document this is"""
        text_lower = text.lower()
        
        if any(keyword in text_lower for keyword in ['rx', 'prescription', 'doctor', 'patient', 'dosage']):
            return "prescription"
        
        if 'ingredients' in text_lower or 'inci' in text_lower:
            return "ingredient_list"
        
        if any(keyword in text_lower for keyword in ['spf', 'oz', 'ml', 'serum', 'cream', 'lotion']):
            return "product_label"
        
        return "unknown"
    
    def process_image(self, image_data: bytes) -> Dict:
        """Process an image and return structured data"""
        text = self.extract_text_from_image(image_data)
        doc_type = self.identify_document_type(text)
        
        result = {
            "raw_text": text,
            "document_type": doc_type
        }
        
        if doc_type == "ingredient_list" or doc_type == "product_label":
            result["ingredients"] = self.parse_ingredient_list(text)
        elif doc_type == "prescription":
            result["prescription_info"] = self.parse_prescription(text)
        
        return result

    def dispose(self):
        """Cleanup resources"""
        pass

