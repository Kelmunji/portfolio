from flask import Blueprint, jsonify

main_bp = Blueprint('main', __name__)

# Sample portfolio data that could be served from the backend
portfolio_data = {
    "skills": [
        {"name": "React", "level": 90},
        {"name": "JavaScript", "level": 85},
        {"name": "Python/Flask", "level": 80},
        {"name": "Tailwind CSS", "level": 95},
        {"name": "Node.js", "level": 75},
        {"name": "UI/UX Design", "level": 85}
    ],
    "projects": [
        {
            "title": "SPA Single Page Application artworks Viewer",
            "description": "This is a simple Single Page Application (SPA) built using HTML, CSS, and JavaScript...",
            "image": "https://images.unsplash.com/photo-1556742049-0cfed4f6a45d?ixlib=rb-4.0.3&auto=format&fit=crop&w=1000&q=80",
            "tags": ["HTML", "CSS", "JavaScript"]
        },
        # Add other projects here
    ],
    "experience": [
        {
            "role": "Full Stack Developer",
            "company": "MORINGA School",
            "period": "2025 - Present",
            "description": "Lead development of multiple web applications using React and Flask..."
        },
        # Add other experiences here
    ]
}

@main_bp.route('/api/portfolio', methods=['GET'])
def get_portfolio_data():
    """Return portfolio data"""
    return jsonify(portfolio_data), 200