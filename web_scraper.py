import trafilatura
import requests
from urllib.parse import urlparse
import logging

def get_website_text_content(url: str) -> str:
    """
    This function takes a url and returns the main text content of the website.
    The text content is extracted using trafilatura and easier to understand.
    The results is not directly readable, better to be summarized by LLM before consume
    by the user.
    """
    try:
        # Validate URL format
        parsed_url = urlparse(url)
        if not parsed_url.scheme or not parsed_url.netloc:
            raise ValueError("Invalid URL format")
        
        # Add https:// if no scheme is provided
        if not parsed_url.scheme:
            url = "https://" + url
        
        # Send a request to the website
        downloaded = trafilatura.fetch_url(url)
        if not downloaded:
            raise Exception("Could not fetch content from URL")
        
        # Extract text content
        text = trafilatura.extract(downloaded)
        if not text:
            raise Exception("Could not extract text content from the webpage")
        
        # Limit content length to prevent overwhelming the AI analysis
        if len(text) > 5000:
            text = text[:5000] + "... [Content truncated for analysis]"
        
        return text
        
    except Exception as e:
        logging.error(f"Error extracting content from {url}: {str(e)}")
        raise Exception(f"Failed to extract content from URL: {str(e)}")

def validate_url(url: str) -> bool:
    """Validate if a URL is properly formatted"""
    try:
        result = urlparse(url)
        return all([result.scheme, result.netloc])
    except Exception:
        return False

def get_domain_from_url(url: str) -> str:
    """Extract domain name from URL"""
    try:
        parsed_url = urlparse(url)
        return parsed_url.netloc
    except Exception:
        return "Unknown domain"
