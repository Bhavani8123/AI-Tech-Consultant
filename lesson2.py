
# Store help articles
articles = [
    {
        "title": "How to change website logo",
        "content": "Open settings and upload your new logo."
    },
    {
        "title": "How to add a new page",
        "content": "Open the page manager and click Add Page."
    }
]

# Create a function to display articles
def show_articles():
    for article in articles:
        print("Article:", article["title"])
        print("Information:", article["content"])
        print("--------------------")

# Call the function
show_articles()
