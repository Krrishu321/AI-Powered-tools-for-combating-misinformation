# Overview

This is an AI-powered misinformation detection web application built with Flask. The application analyzes text content or web pages to identify potential misinformation indicators using Google Cloud AI services. It provides users with credibility scores, risk assessments, and educational resources to help develop digital literacy skills. The system combines natural language processing, sentiment analysis, and web scraping capabilities to deliver comprehensive content analysis.

# User Preferences

Preferred communication style: Simple, everyday language.

# System Architecture

## Frontend Architecture
- **Template Engine**: Jinja2 templates with Bootstrap 5 for responsive UI
- **Styling Framework**: Bootstrap with custom CSS for dark theme support
- **JavaScript**: Vanilla JavaScript for interactive features and animations
- **User Interface**: Single-page application feel with server-side routing
- **Responsive Design**: Mobile-first approach with Bootstrap grid system

## Backend Architecture
- **Web Framework**: Flask with SQLAlchemy ORM for database operations
- **Database Layer**: SQLAlchemy with DeclarativeBase for model definitions
- **Application Structure**: Modular design with separate files for routes, models, and AI analysis
- **Session Management**: Flask sessions with configurable secret keys
- **Error Handling**: Comprehensive logging and user-friendly error messages
- **Web Scraping**: Trafilatura library for content extraction from URLs

## Data Storage
- **Primary Database**: SQLite for development with PostgreSQL support via environment variables
- **Model Design**: Single AnalysisResult model storing content, analysis results, and metadata
- **Data Persistence**: Automatic table creation with Flask-SQLAlchemy
- **Connection Management**: Pool recycling and health checks for database connections

## AI Analysis Engine
- **Natural Language Processing**: Google Cloud Language API for sentiment and entity analysis
- **Pattern Detection**: Custom algorithms for identifying misinformation indicators
- **Credibility Scoring**: Multi-factor scoring system combining sentiment, entities, and language patterns
- **Risk Assessment**: Three-tier risk classification (low, medium, high)

## Content Processing Pipeline
- **Text Analysis**: Direct text input processing with length validation
- **URL Analysis**: Web scraping with content extraction and truncation
- **Content Validation**: Input sanitization and format checking
- **Analysis Storage**: Persistent storage of analysis results with timestamps

# External Dependencies

## Google Cloud Services
- **Language AI**: Google Cloud Language API for sentiment analysis and entity recognition
- **Translation API**: Google Cloud Translate for multi-language support
- **Authentication**: Service account-based authentication for AI services

## Web Scraping Services
- **Trafilatura**: Content extraction from web pages with automatic text cleaning
- **URL Validation**: Built-in URL parsing and validation

## Frontend Dependencies
- **Bootstrap 5**: UI framework with dark theme support via CDN
- **Font Awesome**: Icon library for visual elements
- **Custom CSS**: Application-specific styling and animations

## Python Libraries
- **Flask Ecosystem**: Flask, Flask-SQLAlchemy for web framework and ORM
- **Database**: SQLAlchemy with SQLite/PostgreSQL support
- **HTTP Requests**: Requests library for web scraping operations
- **JSON Processing**: Native Python JSON handling for data serialization

## Development Tools
- **Logging**: Python logging module for debugging and monitoring
- **Environment Variables**: OS environment variable support for configuration
- **Proxy Support**: Werkzeug ProxyFix for deployment behind reverse proxies