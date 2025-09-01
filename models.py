from app import db
from datetime import datetime

class AnalysisResult(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    content = db.Column(db.Text, nullable=False)
    content_type = db.Column(db.String(20), nullable=False)  # 'text' or 'url'
    original_url = db.Column(db.String(500))  # Only for URL analysis
    credibility_score = db.Column(db.Float, nullable=False)
    risk_level = db.Column(db.String(20), nullable=False)  # 'low', 'medium', 'high'
    detected_patterns = db.Column(db.Text)  # JSON string of detected patterns
    analysis_details = db.Column(db.Text)  # JSON string of detailed analysis
    timestamp = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<AnalysisResult {self.id}: {self.risk_level} risk>'
