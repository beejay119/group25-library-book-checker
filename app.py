
from flask import Flask, request, render_template_string
import library_original as lib
import random
import html

app = Flask(__name__)

def page(title, content):
    return render_template_string("""
    <!DOCTYPE html>
    <html>
    <head>
        <meta name="viewport" content="width=device-width, initial-scale=1">
        <title>{{ title }}</title>
        <style>
            body {
                font-family: Arial, sans-serif;
                background: #f3f5f9;
                margin: 0;
                color: #222;
            }
            header {
                background: #17365d;
                color: white;
                padding: 22px 15px;
                text-align: center;
            }
            main {
                max-width: 750px;
                margin: 20px auto;
                padding: 18px;
                background: white;
                border-radius: 12px;
            }
            a, button {
                background: #17365d;
                color: white;
                padding: 11px 15px;
                border-radius: 7px;
                text-decoration: none;
                display: inline-block;
                margin: 5px 3px;
                border: none;
                font-size: 15px;
            }
            input {
                width: 90%;
                padding: 13px;
                margin: 8px 0;
                border: 1px solid #aaa;
                border-radius: 7px;
                font-size: 16px;
            }
            .book {
                background: #f0f3f8;
                padding: 13px;
                margin: 10px 0;
                border-radius: 8px;
            }
            .book a {
                margin-left: 0;
            }
            .back {
                background: #555;
            }
        </style>
    </head>
    <body>
        <header>
            <h1>GROUP 25 LIBRARY</h1>
            <p>Simple Library Book Checker</p>
        </header>
        <main>
            {{ content|safe }}
        </main>
    </body>
    </html>
    """, title=title, content=content)


def book_list(books):
    if not books:
        return "<p>No books found.</p>"

    result = ""
    for book in books:
        title = html.escape(book["title"])
        author = html.escape(book["author"])

        result += f"""
        <div class="book">
            <strong>{title}</strong><br>
            Author: {author}<br>
            <a href="/book?title={html.escape(book['title'])}">
                View book details
            </a>
        </div>
        """
    return result


def category_links():
    result = "<h3>Choose a category</h3>"
    for category in lib.categories:
        name = html.escape(category)
        result += f'<p><a href="/category?name={name}">{name}</a></p>'
    return result


@app.route("/")
def home():
    content = """
    <h2>Welcome to our library!</h2>
    <p>Find books, explore categories and discover where books are located.</p>

    <form action="/search">
        <input name="q" placeholder="Search for a book or category..." required>
        <button type="submit">Search</button>
    </form>

    <h3>Explore the library</h3>
    <p><a href="/all">View all books</a></p>
    <p><a href="/categories">Book categories</a></p>
    <p><a href="/recommend">Recommend a book</a></p>
    <p><a href="/sections">View library sections</a></p>
    """
    return page("Library Home", content)


@app.route("/all")
def all_books():
    content = "<h2>All Available Books</h2>"
    content += book_list(lib.all_books)
    content += '<p><a class="back" href="/">Main menu</a></p>'
    return page("All Books", content)


@app.route("/categories")
def categories():
    content = "<h2>Book Categories</h2>"
    content += category_links()
    content += '<a class="back" href="/">Main menu</a>'
    return page("Categories", content)


@app.route("/category")
def category():
    name = request.args.get("name", "")
    selected = lib.find_categories(name)

    if name in lib.categories:
        selected = [name]

    if not selected:
        return page("Category", "<h2>Category not found</h2><a href='/categories'>Try again</a>")

    books = lib.get_category_books(selected)
    content = "<h2>" + html.escape(", ".join(selected)) + "</h2>"
    content += book_list(books)
    content += '<a class="back" href="/categories">Back to categories</a>'
    return page("Category Books", content)


@app.route("/search")
def search():
    q = request.args.get("q", "").strip()

    if not q:
        return page("Search", "<h2>Enter a book title or category.</h2><a href='/'>Home</a>")

    normal = lib.normalise(q)
    cleaned = lib.normalise(lib.clean_search(q))

    matches = []

    for book in lib.all_books:
        title = lib.normalise(book["title"])
        if normal == title or (cleaned and (cleaned in title or title in cleaned)):
            matches.append(book)

    if not matches:
        found_categories = lib.find_categories(q)
        if found_categories:
            matches = lib.get_category_books(found_categories)

    if matches:
        content = f"<h2>Search results for: {html.escape(q)}</h2>"
        content += book_list(matches)
        content += '<a class="back" href="/">Main menu</a>'
        return page("Search Results", content)

    if lib.is_general_request(q):
        content = "<h2>What would you like to read?</h2>"
        content += category_links()
        return page("Choose a Category", content)

    suggestions = lib.spelling_suggestions(q)
    content = f"<h2>No exact match for: {html.escape(q)}</h2>"

    if suggestions:
        content += "<h3>Did you mean any of these?</h3>"
        for item in suggestions:
            name = html.escape(item["name"])
            if item["type"] == "book":
                link = f"/book?title={name}"
            else:
                link = f"/category?name={name}"
            content += f'<p><a href="{link}">{name}</a></p>'
    else:
        content += "<p>Try another spelling or search term.</p>"

    content += '<a class="back" href="/">Main menu</a>'
    return page("Search", content)


@app.route("/book")
def book_details():
    title = request.args.get("title", "")

    selected = next(
        (b for b in lib.all_books if b["title"] == title),
        None
    )

    if not selected:
        return page("Book", "<h2>Book not found.</h2><a href='/'>Home</a>")

    section = selected["section"]
    row = selected["row"]
    column = selected["column"]
    location = f"{section}-R{row}-C{column}"

    content = f"""
    <h2>{html.escape(selected['title'])}</h2>
    <p><strong>Author:</strong> {html.escape(selected['author'])}</p>
    <p><strong>Category:</strong> {html.escape(selected['category'])}</p>
    <h3>Book Location</h3>
    <p><strong>Section:</strong> {section}</p>
    <p><strong>Row:</strong> {row}</p>
    <p><strong>Column:</strong> {column}</p>
    <p><strong>Location code:</strong> {location}</p>
    <a href="/all">Choose another book</a>
    <a class="back" href="/">Main menu</a>
    """
    return page("Book Details", content)


@app.route("/sections")
def sections():
    content = "<h2>Library Sections</h2>"
    content += "<p>Each section has 5 rows and 2 columns.</p>"
    content += "<p><a href='/section?name=A'>View Section A</a></p>"
    content += "<p><a href='/section?name=B'>View Section B</a></p>"
    content += '<a class="back" href="/">Main menu</a>'
    return page("Library Sections", content)


@app.route("/section")
def section():
    name = request.args.get("name", "").upper()

    if name not in ["A", "B"]:
        return page("Section", "<h2>Section not found.</h2><a href='/sections'>Back</a>")

    books = [b for b in lib.all_books if b["section"] == name]
    content = f"<h2>Section {name}</h2>"
    content += book_list(books)
    content += '<a class="back" href="/sections">Back to sections</a>'
    return page("Section Books", content)


@app.route("/recommend")
def recommend():
    name = request.args.get("category", "")

    if not name:
        content = "<h2>Choose a category for your recommendation</h2>"
        content += category_links()
        return page("Book Recommendation", content)

    selected = lib.find_categories(name)

    if name in lib.categories:
        selected = [name]

    if not selected:
        return page("Recommendation", "<h2>Category not found.</h2><a href='/recommend'>Try again</a>")

    books = lib.get_category_books(selected)
    chosen = random.choice(books)

    content = f"""
    <h2>Our Recommendation</h2>
    <div class="book">
        <h3>{html.escape(chosen['title'])}</h3>
        <p>Author: {html.escape(chosen['author'])}</p>
        <p>Category: {html.escape(chosen['category'])}</p>
        <a href="/book?title={html.escape(chosen['title'])}">View and locate this book</a>
    </div>
    <a href="/recommend?category={html.escape(selected[0])}">Get another recommendation</a>
    <a class="back" href="/">Main menu</a>
    """
    return page("Recommendation", content)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
