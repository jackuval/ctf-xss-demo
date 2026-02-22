from flask import Flask, request, render_template_string
import html

app = Flask(__name__)

# A simple in-memory "database" of articles
articles = [
    "The Art of Prompt Engineering",
    "Understanding Zero-Knowledge Proofs",
    "A Guide to Secure Home Servers"
]

HTML_TEMPLATE = """
<!DOCTYPE html>
<html>
<head><title>Search Page</title></head>
<body>
    <h1>Search Our Articles</h1>
    <form method="get">
        <input type="text" name="query" size="50">
        <button type="submit">Search</button>
    </form>
    <hr>
    <h2>Results for: {{ query }}</h2>
    <ul>
    {% for article in results %}
        <li>{{ article }}</li>
    {% else %}
        <li>No results found.</li>
    {% endfor %}
    </ul>
</body>
</html>
"""

@app.route('/search', methods=['GET'])
def search():
    query = request.args.get('query', '')
    results = []
    if query:
        # VULNERABILITY: The user's query is directly embedded in the HTML without proper escaping.
        # While the article titles themselves are safe, the 'query' variable is not.
        safe_query = query # In a real app, this would be sanitized
        for article in articles:
            if safe_query.lower() in article.lower():
                results.append(article)

    # The vulnerability is here, in the render_template_string call
    return render_template_string(HTML_TEMPLATE, query=query, results=results)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5004)
