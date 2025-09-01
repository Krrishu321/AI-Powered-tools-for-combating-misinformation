// Main JavaScript for Misinformation Detector App

document.addEventListener('DOMContentLoaded', function() {
    // Initialize Bootstrap tooltips
    var tooltipTriggerList = [].slice.call(document.querySelectorAll('[data-bs-toggle="tooltip"]'));
    var tooltipList = tooltipTriggerList.map(function (tooltipTriggerEl) {
        return new bootstrap.Tooltip(tooltipTriggerEl);
    });

    // Add fade-in animations
    addFadeInAnimations();
    
    // Initialize form handlers
    initializeFormHandlers();
    
    // Initialize progress bars
    animateProgressBars();
    
    // Add copy functionality for URLs
    initializeCopyButtons();
});

/**
 * Add fade-in animations to cards and content sections
 */
function addFadeInAnimations() {
    const cards = document.querySelectorAll('.card');
    
    const observerOptions = {
        threshold: 0.1,
        rootMargin: '0px 0px -50px 0px'
    };
    
    const observer = new IntersectionObserver(function(entries) {
        entries.forEach(function(entry) {
            if (entry.isIntersecting) {
                entry.target.classList.add('fade-in-up');
            }
        });
    }, observerOptions);
    
    cards.forEach(function(card) {
        observer.observe(card);
    });
}

/**
 * Initialize form validation and submission handlers
 */
function initializeFormHandlers() {
    // Content type switching on analyze page
    const contentTypeRadios = document.querySelectorAll('input[name="content_type"]');
    if (contentTypeRadios.length > 0) {
        contentTypeRadios.forEach(function(radio) {
            radio.addEventListener('change', handleContentTypeChange);
        });
    }
    
    // Form validation
    const forms = document.querySelectorAll('form');
    forms.forEach(function(form) {
        form.addEventListener('submit', handleFormSubmission);
    });
    
    // Character counter for text areas
    const textareas = document.querySelectorAll('textarea');
    textareas.forEach(function(textarea) {
        addCharacterCounter(textarea);
    });
}

/**
 * Handle content type switching between text and URL
 */
function handleContentTypeChange(event) {
    const contentType = event.target.value;
    const textSection = document.getElementById('textSection');
    const urlSection = document.getElementById('urlSection');
    
    if (contentType === 'text') {
        textSection.classList.remove('d-none');
        urlSection.classList.add('d-none');
        // Clear URL input
        const urlInput = document.getElementById('urlInput');
        if (urlInput) urlInput.value = '';
    } else if (contentType === 'url') {
        textSection.classList.add('d-none');
        urlSection.classList.remove('d-none');
        // Clear text input
        const textInput = document.getElementById('textContentArea');
        if (textInput) textInput.value = '';
    }
}

/**
 * Handle form submission with validation and loading states
 */
function handleFormSubmission(event) {
    const form = event.target;
    const submitBtn = form.querySelector('button[type="submit"]');
    
    // Basic validation
    if (!validateForm(form)) {
        event.preventDefault();
        return false;
    }
    
    // Show loading state
    if (submitBtn) {
        showLoadingState(submitBtn);
    }
    
    return true;
}

/**
 * Validate form inputs
 */
function validateForm(form) {
    const contentType = form.querySelector('input[name="content_type"]:checked');
    if (!contentType) {
        showAlert('Please select a content type.', 'warning');
        return false;
    }
    
    let content = '';
    if (contentType.value === 'text') {
        const textArea = form.querySelector('textarea[name="text_content"]');
        content = textArea ? textArea.value.trim() : '';
    } else if (contentType.value === 'url') {
        const urlInput = form.querySelector('input[name="url_content"]');
        content = urlInput ? urlInput.value.trim() : '';
        
        // Basic URL validation
        if (content && !isValidUrl(content)) {
            showAlert('Please enter a valid URL starting with http:// or https://', 'warning');
            return false;
        }
    }
    
    if (content.length < 10) {
        showAlert('Please provide content with at least 10 characters for analysis.', 'warning');
        return false;
    }
    
    return true;
}

/**
 * Show loading state on submit button
 */
function showLoadingState(button) {
    const originalText = button.querySelector('#btnText');
    const spinner = button.querySelector('#loadingSpinner');
    
    if (originalText) originalText.textContent = 'Analyzing...';
    if (spinner) spinner.classList.remove('d-none');
    
    button.disabled = true;
    button.style.cursor = 'not-allowed';
}

/**
 * Add character counter to textareas
 */
function addCharacterCounter(textarea) {
    const counter = document.createElement('div');
    counter.className = 'text-muted small mt-1';
    counter.textContent = `0 characters`;
    
    textarea.parentNode.appendChild(counter);
    
    textarea.addEventListener('input', function() {
        const count = textarea.value.length;
        counter.textContent = `${count} character${count !== 1 ? 's' : ''}`;
        
        if (count < 10) {
            counter.className = 'text-danger small mt-1';
        } else {
            counter.className = 'text-muted small mt-1';
        }
    });
}

/**
 * Animate progress bars on page load
 */
function animateProgressBars() {
    const progressBars = document.querySelectorAll('.progress-bar');
    
    setTimeout(function() {
        progressBars.forEach(function(bar) {
            const width = bar.style.width;
            bar.style.width = '0%';
            
            setTimeout(function() {
                bar.style.width = width;
            }, 100);
        });
    }, 500);
}

/**
 * Initialize copy buttons for URLs and content
 */
function initializeCopyButtons() {
    // Add copy buttons to URL displays
    const urlDisplays = document.querySelectorAll('a[href^="http"]');
    urlDisplays.forEach(function(urlElement) {
        if (urlElement.textContent.startsWith('http')) {
            addCopyButton(urlElement);
        }
    });
}

/**
 * Add copy button to an element
 */
function addCopyButton(element) {
    const copyBtn = document.createElement('button');
    copyBtn.className = 'btn btn-sm btn-outline-secondary ms-2';
    copyBtn.innerHTML = '<i class="fas fa-copy"></i>';
    copyBtn.title = 'Copy to clipboard';
    
    copyBtn.addEventListener('click', function(e) {
        e.preventDefault();
        copyToClipboard(element.textContent);
        
        // Show feedback
        copyBtn.innerHTML = '<i class="fas fa-check"></i>';
        copyBtn.className = 'btn btn-sm btn-success ms-2';
        
        setTimeout(function() {
            copyBtn.innerHTML = '<i class="fas fa-copy"></i>';
            copyBtn.className = 'btn btn-sm btn-outline-secondary ms-2';
        }, 2000);
    });
    
    element.parentNode.insertBefore(copyBtn, element.nextSibling);
}

/**
 * Copy text to clipboard
 */
function copyToClipboard(text) {
    if (navigator.clipboard && window.isSecureContext) {
        navigator.clipboard.writeText(text);
    } else {
        // Fallback for older browsers
        const textArea = document.createElement('textarea');
        textArea.value = text;
        document.body.appendChild(textArea);
        textArea.focus();
        textArea.select();
        
        try {
            document.execCommand('copy');
        } catch (err) {
            console.error('Failed to copy text: ', err);
        }
        
        document.body.removeChild(textArea);
    }
}

/**
 * Show alert message
 */
function showAlert(message, type = 'info') {
    const alertDiv = document.createElement('div');
    alertDiv.className = `alert alert-${type} alert-dismissible fade show`;
    alertDiv.innerHTML = `
        ${message}
        <button type="button" class="btn-close" data-bs-dismiss="alert"></button>
    `;
    
    // Insert at the top of the container
    const container = document.querySelector('.container');
    if (container) {
        container.insertBefore(alertDiv, container.firstChild);
        
        // Auto-dismiss after 5 seconds
        setTimeout(function() {
            if (alertDiv.parentNode) {
                alertDiv.remove();
            }
        }, 5000);
    }
}

/**
 * Validate URL format
 */
function isValidUrl(string) {
    try {
        new URL(string);
        return true;
    } catch (_) {
        return false;
    }
}

/**
 * Smooth scroll to element
 */
function scrollToElement(elementId) {
    const element = document.getElementById(elementId);
    if (element) {
        element.scrollIntoView({
            behavior: 'smooth',
            block: 'start'
        });
    }
}

/**
 * Initialize educational accordion functionality
 */
function initializeEducationAccordion() {
    const accordionButtons = document.querySelectorAll('.accordion-button');
    
    accordionButtons.forEach(function(button) {
        button.addEventListener('click', function() {
            const icon = button.querySelector('i');
            if (icon) {
                setTimeout(function() {
                    if (button.classList.contains('collapsed')) {
                        icon.style.transform = 'rotate(0deg)';
                    } else {
                        icon.style.transform = 'rotate(90deg)';
                    }
                }, 100);
            }
        });
    });
}

/**
 * Handle pattern severity display
 */
function updatePatternSeverityDisplay() {
    const patternCards = document.querySelectorAll('.pattern-card');
    
    patternCards.forEach(function(card) {
        const severity = card.dataset.severity;
        if (severity) {
            card.classList.add(`severity-${severity}`);
        }
    });
}

/**
 * Initialize result page enhancements
 */
function initializeResultsPage() {
    // Add severity styling to pattern cards
    updatePatternSeverityDisplay();
    
    // Initialize share functionality if needed
    const shareButtons = document.querySelectorAll('.share-btn');
    shareButtons.forEach(function(btn) {
        btn.addEventListener('click', handleShare);
    });
}

/**
 * Handle sharing results
 */
function handleShare(event) {
    event.preventDefault();
    
    if (navigator.share) {
        navigator.share({
            title: 'Misinformation Analysis Results',
            text: 'Check out this content analysis for potential misinformation.',
            url: window.location.href
        });
    } else {
        // Fallback to copying URL
        copyToClipboard(window.location.href);
        showAlert('Link copied to clipboard!', 'success');
    }
}

// Initialize page-specific functionality based on current page
if (window.location.pathname.includes('/education')) {
    document.addEventListener('DOMContentLoaded', initializeEducationAccordion);
} else if (window.location.pathname.includes('/results')) {
    document.addEventListener('DOMContentLoaded', initializeResultsPage);
}
