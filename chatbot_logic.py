import json
import string
# pyrefly: ignore [missing-import]
import nltk
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import os

# Download required NLTK data for tokenization
try:
    nltk.data.find('tokenizers/punkt')
except LookupError:
    nltk.download('punkt', quiet=True)
try:
    nltk.data.find('tokenizers/punkt_tab')
except LookupError:
    nltk.download('punkt_tab', quiet=True)


class FAQChatbot:
    def __init__(self, data_path='faq_data.json'):
        """
        Initialize the chatbot by loading FAQ data and setting up the NLP pipeline.
        """
        self.faq_data = self._load_data(data_path)
        self.questions = [item['question'] for item in self.faq_data]
        self.answers = [item['answer'] for item in self.faq_data]
        
        # Initialize the TF-IDF Vectorizer
        # We pass our custom _preprocess_text method to handle tokenization
        # and use 'english' stop_words to ignore common, non-informative words.
        self.vectorizer = TfidfVectorizer(tokenizer=self._preprocess_text, stop_words='english', token_pattern=None)
        
        # Fit the vectorizer on the pre-defined questions to create a document-term matrix
        if self.questions:
            self.faq_vectors = self.vectorizer.fit_transform(self.questions)
        else:
            self.faq_vectors = None
            
        self.fallback_response = "I'm sorry, I couldn't understand that. Could you rephrase your question? Alternatively, contact us at support@horizontechx.com."

    def _load_data(self, data_path):
        """Load the JSON file containing questions and answers."""
        if not os.path.exists(data_path):
            return []
        with open(data_path, 'r') as file:
            data = json.load(file)
            return data.get('faqs', [])

    def _preprocess_text(self, text):
        """
        Preprocess text: lowercasing, removing punctuation, and tokenizing.
        """
        # Convert to lowercase
        text = text.lower()
        # Remove punctuation
        text = text.translate(str.maketrans('', '', string.punctuation))
        # Tokenize using NLTK
        tokens = nltk.word_tokenize(text)
        return tokens

    def get_response(self, user_query, threshold=0.3):
        """
        Takes a user query, compares it to predefined FAQs, and returns the best matching answer.
        """
        if self.faq_vectors is None or self.faq_vectors.shape[0] == 0:
            return "FAQ data is currently unavailable."

        # Vectorize the user query using the pre-fitted vectorizer
        query_vector = self.vectorizer.transform([user_query])
        
        # Calculate cosine similarity between the query and all FAQ questions
        similarities = cosine_similarity(query_vector, self.faq_vectors)
        
        # Find the index of the highest similarity score
        best_match_idx = similarities.argmax()
        highest_similarity = similarities[0, best_match_idx]
        
        # If the similarity score is above the threshold, return the corresponding answer
        if highest_similarity >= threshold:
            return self.answers[best_match_idx]
        else:
            # Fallback for unknown questions
            return self.fallback_response
