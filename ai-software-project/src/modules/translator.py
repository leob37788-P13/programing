class Translator:
    def __init__(self):
        self.supported_languages = ['en', 'yo', 'ha', 'ig']  # English, Yoruba, Hausa, Igbo

    def translate_text(self, text, target_language):
        # Simple translation logic for demonstration purposes
        translations = {
            'hello': {'yo': 'bawo', 'ha': 'sannu', 'ig': 'ndewo'},
            'how are you': {'yo': 'bawo ni', 'ha': 'ya ya dai', 'ig': 'kedu'},
            'thanks': {'yo': 'ese', 'ha': 'na gode', 'ig': 'dalụ'},
            'good morning': {'yo': 'ekaaro', 'ha': 'ina kwana', 'ig': 'ututu oma'},
            'good night': {'yo': 'odaaro', 'ha': 'sa lafiya', 'ig': 'ka chi ekeleoma'},
            'friend': {'yo': 'ore', 'ha': 'aboki', 'ig': 'enyi'},
            'food': {'yo': 'ounje', 'ha': 'abinci', 'ig': 'nri'},
            'love': {'yo': 'ife', 'ha': 'so', 'ig': 'ihunanya'},
        }
        
        for lang in self.supported_languages:
            if lang == target_language and text in translations:
                return translations[text].get(target_language, "Translation not found.")
        
        return "Translation not available for the specified language."

    def get_supported_languages(self):
        return self.supported_languages