"""
Shreya Kumari - Creative Portfolio
Python Flask Application
"""

from flask import Flask, render_template

app = Flask(__name__)

# Portfolio Data
PORTFOLIO_DATA = {
    "name": "Shreya Kumari",
    "tagline": "Creative Designer & Video Editor",
    "email": "hello@shreyakumari.com",
    "location": "Noida, India & Remote",
    
    "social_links": {
        "linkedin": "#"
    },
    
    # Google Drive Links for each section
    "drive_links": {
        "resume": "https://drive.google.com/drive/folders/YOUR_RESUME_FOLDER_ID",  # Replace with your Drive link
        "videos": "https://drive.google.com/drive/folders/YOUR_VIDEOS_FOLDER_ID",  # Replace with your Drive link
        "graphics": "https://drive.google.com/drive/folders/YOUR_GRAPHICS_FOLDER_ID"  # Replace with your Drive link
    }
}


@app.route("/")
def home():
    """Render the portfolio homepage"""
    return render_template("index.html", data=PORTFOLIO_DATA)


if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8080))
    # Disable debug mode in production
    debug_mode = os.environ.get("FLASK_ENV") == "development"
    app.run(host="0.0.0.0", port=port, debug=debug_mode)
