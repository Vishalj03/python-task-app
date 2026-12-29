from flask import Flask, render_template_string

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html>
<head>
    <title>Vishal's Python CI/CD App</title>
    <style>
        body { font-family: Arial, sans-serif; background: #0f172a; color: white; text-align: center; padding-top: 80px; }
        .box { background: #1e293b; padding: 30px; border-radius: 12px; display: inline-block; width: 420px; box-shadow: 0 8px 20px rgba(0,0,0,0.4); }
        h1 { color: #38bdf8; }
        ul { text-align: left; line-height: 2; font-size: 16px; }
        .tag { background: #22c55e; color: black; padding: 5px 12px; border-radius: 15px; font-weight: bold; font-size: 13px; }
    </style>
</head>
<body>
    <div class="box">
        <h1>Python Flask App ??</h1>
        <p>Deployed via GitHub + Jenkins + Docker</p>
        <span class="tag">LIVE ON PORT 8095</span>
        <hr style="border-color: #334155; margin: 20px 0;">
        <ul>
            <li>? 1. GitHub Code Push</li>
            <li>? 2. Jenkins Pipeline Build</li>
            <li>? 3. Python Docker Container</li>
        </ul>
    </div>
</body>
</html>
"""

@app.route("/")
def home():
    return render_template_string(HTML_PAGE)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
