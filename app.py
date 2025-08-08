from flask import Flask, request, render_template_string
import requests

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<title>Simple Google Drive Link Checker</title>
<h1>Paste Google Drive links (one per line):</h1>
<form method=post>
  <textarea name=links rows=10 cols=70></textarea><br>
  <input type=submit value=Check>
</form>
{% if results %}
<h2>Results:</h2>
<ul>
  {% for link, status in results %}
    <li><b>{{ link }}</b> - {{ status }}</li>
  {% endfor %}
</ul>
{% endif %}
"""

def check_link(link):
    try:
        response = requests.head(link, allow_redirects=True, timeout=5)
        if response.status_code == 200:
            return "Valid"
        else:
            return f"Invalid (Status code: {response.status_code})"
    except:
        return "Invalid (Request failed)"

@app.route('/', methods=['GET', 'POST'])
def index():
    results = []
    if request.method == 'POST':
        links = request.form['links'].strip().split('\n')
        for link in links:
            link = link.strip()
            if not link:
                continue
            status = check_link(link)
            results.append((link, status))
    return render_template_string(HTML_TEMPLATE, results=results)

if __name__ == '__main__':
    app.run()
