import PyPDF2
from models.llm_interface import GeminiClient

class ContentProcessor:
    def __init__(self, gemini_api_key):
        self.gemini_client = GeminiClient(gemini_api_key)

    def process_pdf(self, file_path):
        with open(file_path, 'rb') as f:
            reader = PyPDF2.PdfReader(f)
            text = ''
            for page in reader.pages:
                text += page.extract_text()
        return text

    def analyze_text(self, text):
        prompt = f'Extract the key concepts from this text:\n\n{text}'
        analysis = self.gemini_client.generate_text(prompt)
        return analysis
