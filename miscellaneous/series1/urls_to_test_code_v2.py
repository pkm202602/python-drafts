# urls_to_test_code_v2.py
"""

Optional: Interactive Menu Version

If you don't want all 10 tabs opening at once every time you run the file, replace the if __name__ == "__main__": block with this to pick specific tools or open them by category:


if __name__ == "__main__":
    print("0. Open ALL URLs")
    for i, link in enumerate(URLS, start=1):
        print(f"{i}. {link}")

    choice = input("\nEnter a number (or 0 for all): ").strip()
    if choice == "0":
        open_all_urls(URLS)
    elif choice.isdigit() and 1 <= int(choice) <= len(URLS):
        webbrowser.open_new_tab(URLS[int(choice) - 1])
    else:
        print("Invalid selection.")



Would you like me to modify the script to:
• Open them in a specific browser (like Chrome, Firefox, or Brave) instead of your system default?
• Group the links into categories (e.g., Markdown, Python, Diagrams) so you only launch what you need?




"""



Group the links into categories (e.g., Markdown, Python, Diagrams) so you only launch what you need?

Here is the updated url_to_test_code.py script organized into categories so you can launch only the specific group of tools you need:

# url_to_test_code.py
import time
import webbrowser

"""
Categorized URLs for online editing, testing, and documentation.
"""

CATEGORIES = {
    "1": {
        "name": "Markdown & README Editors",
        "urls": [
            ("JotBird Markdown Editor", "https://jotbird.com"),
            ("Make a README", "https://makeareadme.com"),
            ("readme.so Editor", "https://readme.so"),
            ("CommonMark Reference", "https://commonmark.org"),
        ],
    },
    "2": {
        "name": "Python Online IDEs",
        "urls": [
            ("Python Online IDE", "https://pythononline.net"),
            (
                "Programiz Python Compiler",
                "https://programiz.com",
            ),
        ],
    },
    "3": {
        "name": "Diagrams & Repo Visualizers",
        "urls": [
            (
                "Mermaid Diagram Generator",
                "https://readmecodegen.com",
            ),
            (
                "Folder Structure Editor",
                "https://readmecodegen.com",
            ),
            ("GitDiagram", "https://gitdiagram.com"),
            ("draw.io (diagrams.net)", "https://diagrams.net"),
        ],
    },
}


def open_urls(url_items, delay=0.5):
    print(f"\nLaunching {len(url_items)} tab(s)...\n")
    for label, url in url_items:
        print(f" -> Opening {label}: {url}")
        webbrowser.open_new_tab(url)
        time.sleep(delay)
    print("\nDone!")


def main():
    print("=== Select a Category to Launch ===")
    print("0. Open ALL Categories (10 tabs)")
    for key, category in CATEGORIES.items():
        print(
            f"{key}. {category['name']} ({len(category['urls'])} tabs)"
        )

    choice = input("\nEnter your choice (0-3): ").strip()

    if choice == "0":
        all_urls = [
            item
            for cat in CATEGORIES.values()
            for item in cat["urls"]
        ]
        open_urls(all_urls)
    elif choice in CATEGORIES:
        selected = CATEGORIES[choice]
        print(f"\nSelected: {selected['name']}")
        open_urls(selected["urls"])
    else:
        print("\nInvalid selection. Please run the script again and pick 0, 1, 2, or 3.")


if __name__ == "__main__":
    main()




"""
How It Works

• Option 1 (Markdown & README): Opens JotBird, Make a README, readme.so, and CommonMark.
• Option 2 (Python Online IDEs): Opens Python Online and Programiz.
• Option 3 (Diagrams & Visualizers): Opens Mermaid Generator, Folder Structure Editor, GitDiagram, and draw.io.
• Option 0 (All): Launches all 10 tools at once.
Would you like to add any of these enhancements:
• Support for command-line flags (e.g., running python url_to_test_code.py python to skip the menu prompt)?
• A fourth category or additional URLs to the dictionary?


"""
