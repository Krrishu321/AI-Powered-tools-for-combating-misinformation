from flask import render_template, request, jsonify, redirect, url_for, flash
from app import app, db
from models import AnalysisResult
from ai_analysis import analyze_content
from web_scraper import get_website_text_content
import json
import logging

@app.route('/')
def index():
    """Home page with input options"""
    return render_template('index.html')

@app.route('/analyze', methods=['GET', 'POST'])
def analyze():
    """Analysis page for text or URL input"""
    if request.method == 'POST':
        content_type = request.form.get('content_type')
        
        if content_type == 'text':
            content = request.form.get('text_content', '').strip()
            original_url = None
        elif content_type == 'url':
            url = request.form.get('url_content', '').strip()
            try:
                content = get_website_text_content(url)
                original_url = url
                if not content:
                    flash('Could not extract content from the provided URL. Please try a different URL or use text input.', 'danger')
                    return render_template('analyze.html')
            except Exception as e:
                logging.error(f"Error scraping URL {url}: {str(e)}")
                flash('Error accessing the URL. Please check the URL and try again.', 'danger')
                return render_template('analyze.html')
        else:
            flash('Please select a valid content type.', 'danger')
            return render_template('analyze.html')
        
        if not content or len(content.strip()) < 10:
            flash('Please provide content with at least 10 characters for analysis.', 'warning')
            return render_template('analyze.html')
        
        try:
            # Perform AI analysis
            analysis_result = analyze_content(content)
            
            # Save to database
            result = AnalysisResult(
                content=content[:1000],  # Limit stored content length
                content_type=content_type,
                original_url=original_url,
                credibility_score=analysis_result['credibility_score'],
                risk_level=analysis_result['risk_level'],
                detected_patterns=json.dumps(analysis_result['detected_patterns']),
                analysis_details=json.dumps(analysis_result['analysis_details'])
            )
            
            db.session.add(result)
            db.session.commit()
            
            return redirect(url_for('results', result_id=result.id))
            
        except Exception as e:
            logging.error(f"Error during analysis: {str(e)}")
            flash('An error occurred during analysis. Please try again.', 'danger')
            return render_template('analyze.html')
    
    return render_template('analyze.html')

@app.route('/results/<int:result_id>')
def results(result_id):
    """Display analysis results"""
    result = AnalysisResult.query.get_or_404(result_id)
    
    # Parse JSON fields
    detected_patterns = json.loads(result.detected_patterns) if result.detected_patterns else []
    analysis_details = json.loads(result.analysis_details) if result.analysis_details else {}
    
    return render_template('results.html', 
                         result=result,
                         detected_patterns=detected_patterns,
                         analysis_details=analysis_details)

@app.route('/education')
def education():
    """Educational content about misinformation"""
    return render_template('education.html')

@app.route('/api/analyze', methods=['POST'])
def api_analyze():
    """API endpoint for analysis (for potential AJAX usage)"""
    try:
        data = request.get_json()
        content = data.get('content', '').strip()
        
        if len(content) < 10:
            return jsonify({'error': 'Content too short for analysis'}), 400
        
        analysis_result = analyze_content(content)
        return jsonify(analysis_result)
        
    except Exception as e:
        logging.error(f"API analysis error: {str(e)}")
        return jsonify({'error': 'Analysis failed'}), 500

@app.errorhandler(404)
def not_found_error(error):
    return render_template('base.html', 
                         page_title='Page Not Found',
                         content='<div class="text-center"><h1>404 - Page Not Found</h1><p>The page you are looking for does not exist.</p></div>'), 404

@app.errorhandler(500)
def internal_error(error):
    db.session.rollback()
    return render_template('base.html', 
                         page_title='Server Error',
                         content='<div class="text-center"><h1>500 - Internal Server Error</h1><p>Something went wrong. Please try again later.</p></div>'), 500
