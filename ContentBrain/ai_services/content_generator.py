import os
import random
import nltk
from nltk.tokenize import sent_tokenize
from typing import List, Dict, Any
import json

class ContentGenerator:
    def __init__(self):
        # Initialize NLTK resources
        nltk.download('punkt', quiet=True)
        self.topics = [
            "AI in Content Creation", "Monetization Strategies",
            "Audience Engagement", "Social Media Growth",
            "Content Analytics", "SEO Optimization"
        ]
        
    def generate_topic_ideas(self, count: int = 5) -> List[Dict[str, str]]:
        """Generate content topic ideas"""
        return [{
            'id': i + 1,
            'title': f"{random.choice(self.topics)}: {random.choice(['How to', 'The Ultimate Guide to', '5 Ways to'])} {random.choice(['Maximize', 'Improve', 'Grow'])} Your {random.choice(['Audience', 'Engagement', 'Revenue'])}",
            'difficulty': random.choice(['Beginner', 'Intermediate', 'Advanced']),
            'estimated_time': f"{random.randint(5, 30)} min read"
        } for i in range(count)]

    def generate_content_outline(self, topic: str) -> Dict[str, Any]:
        """Generate content outline for a given topic"""
        return {
            'topic': topic,
            'introduction': f"Introduction to {topic}",
            'sections': [
                f"Understanding {topic.split(':')[0] if ':' in topic else topic}",
                f"Benefits of {topic.split(':')[0] if ':' in topic else topic}",
                f"How to implement {topic.split(':')[0].lower() if ':' in topic else topic.lower()}",
                f"Case studies/examples",
                f"Conclusion and next steps"
            ],
            'keywords': [word.lower() for word in topic.split() if len(word) > 3][:5],
            'estimated_reading_time': f"{random.randint(5, 15)} minutes"
        }

    def analyze_content(self, text: str) -> Dict[str, Any]:
        """Analyze content and provide suggestions"""
        sentences = sent_tokenize(text)
        word_count = len(text.split())
        
        return {
            'word_count': word_count,
            'sentence_count': len(sentences),
            'avg_sentence_length': round(word_count / len(sentences)) if sentences else 0,
            'readability': random.choice(['Good', 'Fair', 'Excellent']),
            'suggestions': [
                "Consider adding more examples",
                "Try including statistics or data points",
                "Add a call-to-action at the end"
            ][:random.randint(1, 3)]
        }

# Example usage
if __name__ == "__main__":
    generator = ContentGenerator()
    
    # Generate topic ideas
    print("\n=== Topic Ideas ===")
    topics = generator.generate_topic_ideas(3)
    for topic in topics:
        print(f"{topic['id']}. {topic['title']} ({topic['difficulty']} - {topic['estimated_time']})")
    
    # Generate outline for the first topic
    if topics:
        print("\n=== Content Outline ===")
        outline = generator.generate_content_outline(topics[0]['title'])
        print(f"Topic: {outline['topic']}")
        print("Sections:")
        for i, section in enumerate(outline['sections'], 1):
            print(f"  {i}. {section}")
        
        # Analyze sample content
        print("\n=== Content Analysis ===")
        sample_text = """
        ContentBrain helps creators generate engaging content ideas and optimize their workflow. 
        With AI-powered suggestions, you can create better content faster. 
        The platform provides analytics to track performance and improve your strategy.
        """
        analysis = generator.analyze_content(sample_text)
        print(f"Word count: {analysis['word_count']}")
        print(f"Readability: {analysis['readability']}")
        print("Suggestions:", ", ".join(analysis['suggestions']))
