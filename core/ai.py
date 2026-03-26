import google.generativeai as genai
import os
import time
import re

class GeminiAIEngine:
    def __init__(self, api_key, model_name="gemini-2.5-flash-lite"):
        genai.configure(api_key=api_key)
        self.model_name = model_name.replace("models/", "")
        self.model = genai.GenerativeModel(self.model_name)

    def transcribe_to_list(self, audio_path, segment_count):
        """
        Returns a list of strings, one for each segment.
        """
        try:
            audio_file = genai.upload_file(path=audio_path)
            while audio_file.state.name == "PROCESSING":
                time.sleep(1)
                audio_file = genai.get_file(audio_file.name)

            prompt = f"""
            This audio contains {segment_count} distinct speaking segments.
            Transcribe each segment accurately in Myanmar language.
            Return exactly {segment_count} items in a numbered list.
            Format:
            1. [Text]
            2. [Text]
            ...
            Only output the Myanmar text. No explanations.
            """
            
            response = self.model.generate_content([prompt, audio_file])
            genai.delete_file(audio_file.name)

            if response and response.text:
                raw = response.text.strip()
                # Extract using regex to be safe
                lines = re.findall(r"^\d+\.\s*(.*)$", raw, re.MULTILINE)
                if not lines: # Fallback if AI didn't follow numbering
                    lines = [l.strip() for l in raw.split('\n') if l.strip()]
                
                # Ensure we match the segment count
                while len(lines) < segment_count:
                    lines.append("...")
                return lines[:segment_count]
            
            return ["..."] * segment_count
        except Exception as e:
            print(f"Gemini Error: {e}")
            return ["..."] * segment_count
