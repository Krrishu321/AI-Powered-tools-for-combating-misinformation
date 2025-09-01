import os
import re
import logging
from google.cloud import language_v1
from google.cloud import translate_v2 as translate
import json

# Initialize Google Cloud clients
try:
    language_client = language_v1.LanguageServiceClient()
    translate_client = translate.Client()
except Exception as e:
    logging.warning(f"Failed to initialize Google Cloud clients: {str(e)}")
    language_client = None
    translate_client = None

def analyze_content(content):
    """
    Analyze content for misinformation indicators using Google Cloud AI
    Returns a comprehensive analysis with credibility score and detected patterns
    """
    analysis_result = {
        'credibility_score': 0.0,
        'risk_level': 'unknown',
        'detected_patterns': [],
        'analysis_details': {
            'sentiment_analysis': {},
            'entity_analysis': {},
            'language_features': {},
            'credibility_indicators': {}
        }
    }
    
    try:
        # Perform sentiment analysis
        sentiment_data = analyze_sentiment(content)
        analysis_result['analysis_details']['sentiment_analysis'] = sentiment_data
        
        # Perform entity analysis
        entity_data = analyze_entities(content)
        analysis_result['analysis_details']['entity_analysis'] = entity_data
        
        # Analyze language features for misinformation patterns
        language_features = analyze_language_patterns(content)
        analysis_result['analysis_details']['language_features'] = language_features
        
        # Calculate credibility score based on all factors
        credibility_score = calculate_credibility_score(sentiment_data, entity_data, language_features)
        analysis_result['credibility_score'] = credibility_score
        
        # Determine risk level
        if credibility_score >= 0.7:
            analysis_result['risk_level'] = 'low'
        elif credibility_score >= 0.4:
            analysis_result['risk_level'] = 'medium'
        else:
            analysis_result['risk_level'] = 'high'
        
        # Detect specific misinformation patterns
        patterns = detect_misinformation_patterns(content, sentiment_data, entity_data, language_features)
        analysis_result['detected_patterns'] = patterns
        
        # Generate credibility indicators
        credibility_indicators = generate_credibility_indicators(
            sentiment_data, entity_data, language_features, patterns
        )
        analysis_result['analysis_details']['credibility_indicators'] = credibility_indicators
        
    except Exception as e:
        logging.error(f"Error in content analysis: {str(e)}")
        # Fallback to basic pattern analysis if Google Cloud fails
        fallback_result = fallback_analysis(content)
        return fallback_result
    
    return analysis_result

def analyze_sentiment(content):
    """Analyze sentiment using Google Cloud Natural Language API"""
    if not language_client:
        return {'score': 0, 'magnitude': 0, 'error': 'API unavailable'}
    
    try:
        document = language_v1.Document(content=content, type_=language_v1.Document.Type.PLAIN_TEXT)
        response = language_client.analyze_sentiment(request={'document': document})
        
        sentiment = response.document_sentiment
        return {
            'score': sentiment.score,
            'magnitude': sentiment.magnitude,
            'sentences': [
                {
                    'text': sentence.text.content,
                    'sentiment_score': sentence.sentiment.score
                }
                for sentence in response.sentences[:5]  # Limit to first 5 sentences
            ]
        }
    except Exception as e:
        logging.error(f"Sentiment analysis error: {str(e)}")
        return {'score': 0, 'magnitude': 0, 'error': str(e)}

def analyze_entities(content):
    """Analyze entities using Google Cloud Natural Language API"""
    if not language_client:
        return {'entities': [], 'error': 'API unavailable'}
    
    try:
        document = language_v1.Document(content=content, type_=language_v1.Document.Type.PLAIN_TEXT)
        response = language_client.analyze_entities(request={'document': document})
        
        entities = []
        for entity in response.entities:
            entities.append({
                'name': entity.name,
                'type': entity.type_.name,
                'salience': entity.salience,
                'mentions': len(entity.mentions)
            })
        
        return {'entities': entities}
    except Exception as e:
        logging.error(f"Entity analysis error: {str(e)}")
        return {'entities': [], 'error': str(e)}

def analyze_language_patterns(content):
    """Analyze language patterns that might indicate misinformation"""
    features = {
        'word_count': len(content.split()),
        'sentence_count': len(re.split(r'[.!?]+', content)),
        'exclamation_count': content.count('!'),
        'question_count': content.count('?'),
        'caps_ratio': sum(1 for c in content if c.isupper()) / max(len(content), 1),
        'emotional_words': 0,
        'urgency_words': 0,
        'absolute_words': 0,
        'personal_pronouns': 0
    }
    
    # Emotional words that might indicate bias
    emotional_words = ['amazing', 'terrible', 'shocking', 'unbelievable', 'outrageous', 'incredible', 'devastating', 'miracle']
    urgency_words = ['urgent', 'immediately', 'now', 'quickly', 'hurry', 'emergency', 'breaking', 'alert']
    absolute_words = ['always', 'never', 'all', 'none', 'everyone', 'nobody', 'everything', 'nothing']
    personal_pronouns = ['i', 'you', 'we', 'they', 'us', 'them']
    
    content_lower = content.lower()
    words = content_lower.split()
    
    features['emotional_words'] = sum(1 for word in emotional_words if word in content_lower)
    features['urgency_words'] = sum(1 for word in urgency_words if word in content_lower)
    features['absolute_words'] = sum(1 for word in absolute_words if word in content_lower)
    features['personal_pronouns'] = sum(1 for word in personal_pronouns if word in words)
    
    # Calculate ratios
    word_count = max(features['word_count'], 1)
    features['emotional_ratio'] = features['emotional_words'] / word_count
    features['urgency_ratio'] = features['urgency_words'] / word_count
    features['absolute_ratio'] = features['absolute_words'] / word_count
    
    return features

def calculate_credibility_score(sentiment_data, entity_data, language_features):
    """Calculate overall credibility score based on various factors"""
    score = 0.5  # Start with neutral score
    
    # Sentiment analysis factors
    if 'score' in sentiment_data:
        sentiment_score = sentiment_data['score']
        sentiment_magnitude = sentiment_data.get('magnitude', 0)
        
        # Extreme sentiment might indicate bias
        if abs(sentiment_score) > 0.5 and sentiment_magnitude > 0.8:
            score -= 0.2
        elif abs(sentiment_score) < 0.2:  # Neutral sentiment is often more credible
            score += 0.1
    
    # Entity analysis factors
    entities = entity_data.get('entities', [])
    if entities:
        # More named entities often indicate more factual content
        entity_count = len(entities)
        if entity_count > 3:
            score += 0.1
        
        # Check for person entities (might indicate personal opinions)
        person_entities = [e for e in entities if e['type'] == 'PERSON']
        if len(person_entities) > 2:
            score -= 0.05
    
    # Language pattern factors
    caps_ratio = language_features.get('caps_ratio', 0)
    if caps_ratio > 0.1:  # Too many caps might indicate shouting/emphasis
        score -= 0.15
    
    emotional_ratio = language_features.get('emotional_ratio', 0)
    if emotional_ratio > 0.05:  # Too many emotional words
        score -= 0.1
    
    urgency_ratio = language_features.get('urgency_ratio', 0)
    if urgency_ratio > 0.02:  # Urgency words might indicate manipulation
        score -= 0.15
    
    absolute_ratio = language_features.get('absolute_ratio', 0)
    if absolute_ratio > 0.03:  # Absolute statements might indicate bias
        score -= 0.1
    
    # Ensure score is between 0 and 1
    return max(0.0, min(1.0, score))

def detect_misinformation_patterns(content, sentiment_data, entity_data, language_features):
    """Detect specific patterns commonly associated with misinformation"""
    patterns = []
    
    # Pattern 1: Extreme emotional language
    if language_features.get('emotional_ratio', 0) > 0.05:
        patterns.append({
            'pattern': 'Emotional Language',
            'description': 'Contains high levels of emotional or sensational language',
            'severity': 'medium'
        })
    
    # Pattern 2: Urgency and pressure tactics
    if language_features.get('urgency_ratio', 0) > 0.02:
        patterns.append({
            'pattern': 'Urgency Tactics',
            'description': 'Uses urgent language to pressure immediate action',
            'severity': 'high'
        })
    
    # Pattern 3: Absolute statements
    if language_features.get('absolute_ratio', 0) > 0.03:
        patterns.append({
            'pattern': 'Absolute Statements',
            'description': 'Makes sweeping generalizations without nuance',
            'severity': 'medium'
        })
    
    # Pattern 4: Excessive capitalization
    if language_features.get('caps_ratio', 0) > 0.1:
        patterns.append({
            'pattern': 'Excessive Capitalization',
            'description': 'Uses excessive capital letters for emphasis',
            'severity': 'low'
        })
    
    # Pattern 5: Extreme sentiment
    sentiment_score = sentiment_data.get('score', 0)
    sentiment_magnitude = sentiment_data.get('magnitude', 0)
    if abs(sentiment_score) > 0.6 and sentiment_magnitude > 0.8:
        patterns.append({
            'pattern': 'Extreme Sentiment',
            'description': 'Shows very strong positive or negative sentiment',
            'severity': 'medium'
        })
    
    # Pattern 6: Lack of specific entities (might indicate vague claims)
    entities = entity_data.get('entities', [])
    if len(entities) < 2 and language_features.get('word_count', 0) > 50:
        patterns.append({
            'pattern': 'Vague Claims',
            'description': 'Makes claims without specific names, places, or organizations',
            'severity': 'medium'
        })
    
    return patterns

def generate_credibility_indicators(sentiment_data, entity_data, language_features, patterns):
    """Generate specific indicators about content credibility"""
    indicators = {
        'positive_indicators': [],
        'negative_indicators': [],
        'neutral_indicators': []
    }
    
    # Positive indicators
    if abs(sentiment_data.get('score', 0)) < 0.3:
        indicators['positive_indicators'].append('Neutral tone suggests objectivity')
    
    entities = entity_data.get('entities', [])
    if len(entities) > 2:
        indicators['positive_indicators'].append(f'Contains {len(entities)} specific entities (names, places, organizations)')
    
    if language_features.get('caps_ratio', 0) < 0.05:
        indicators['positive_indicators'].append('Uses appropriate capitalization')
    
    # Negative indicators
    for pattern in patterns:
        if pattern['severity'] == 'high':
            indicators['negative_indicators'].append(f"High risk: {pattern['description']}")
        elif pattern['severity'] == 'medium':
            indicators['negative_indicators'].append(f"Moderate concern: {pattern['description']}")
    
    # Neutral indicators
    word_count = language_features.get('word_count', 0)
    if word_count > 0:
        indicators['neutral_indicators'].append(f'Content length: {word_count} words')
    
    sentence_count = language_features.get('sentence_count', 0)
    if sentence_count > 0:
        indicators['neutral_indicators'].append(f'Contains {sentence_count} sentences')
    
    return indicators

def fallback_analysis(content):
    """Fallback analysis when Google Cloud APIs are unavailable"""
    logging.info("Using fallback analysis method")
    
    # Basic pattern analysis
    language_features = analyze_language_patterns(content)
    
    # Simple credibility score based on language features
    score = 0.5
    
    if language_features.get('caps_ratio', 0) > 0.1:
        score -= 0.2
    if language_features.get('emotional_ratio', 0) > 0.05:
        score -= 0.15
    if language_features.get('urgency_ratio', 0) > 0.02:
        score -= 0.2
    
    score = max(0.0, min(1.0, score))
    
    # Determine risk level
    if score >= 0.6:
        risk_level = 'low'
    elif score >= 0.3:
        risk_level = 'medium'
    else:
        risk_level = 'high'
    
    patterns = []
    if language_features.get('caps_ratio', 0) > 0.1:
        patterns.append({
            'pattern': 'Excessive Capitalization',
            'description': 'Uses excessive capital letters',
            'severity': 'medium'
        })
    
    return {
        'credibility_score': score,
        'risk_level': risk_level,
        'detected_patterns': patterns,
        'analysis_details': {
            'sentiment_analysis': {'note': 'Fallback mode - limited analysis'},
            'entity_analysis': {'note': 'Fallback mode - limited analysis'},
            'language_features': language_features,
            'credibility_indicators': {
                'positive_indicators': ['Basic pattern analysis completed'],
                'negative_indicators': ['Limited analysis - Google Cloud APIs unavailable'],
                'neutral_indicators': [f"Content length: {language_features.get('word_count', 0)} words"]
            }
        }
    }
