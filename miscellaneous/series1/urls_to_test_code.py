# urls_to_test_code.py
"""
These are url_to_test_code online while editing.


https://www.jotbird.com/app
https://www.makeareadme.com/
https://pythononline.net/
https://www.programiz.com/python-programming/online-compiler/
https://www.readmecodegen.com/mermaid-generator
https://www.readmecodegen.com/file-tree/create-folder-structure-online 
https://gitdiagram.com/
https://readme.so/editor
https://app.diagrams.net/
https://commonmark.org/help/


Here is the complete url_to_test_code.py script that opens all 10 of those links in your default web browser when you run it:

"""
# url_to_test_code.py
import time
import webbrowser

"""
These are url_to_test_code online while editing:
- JotBird | Online Markdown Editor
- Make a README
- Python Online IDE
- Programiz Python Online Compiler
- Mermaid Diagram Generator
- Folder Structure Editor
- GitDiagram
- readme.so Editor
- draw.io (diagrams.net)
- CommonMark Markdown Reference
"""

URLS = [
    "https://www.jotbird.com/app",
    "https://www.makeareadme.com/",
    "https://pythononline.net/",
    "https://www.programiz.com/python-programming/online-compiler/",
    "https://www.readmecodegen.com/mermaid-generator",
    "https://www.readmecodegen.com/file-tree/create-folder-structure-online",
    "https://gitdiagram.com/",
    "https://readme.so/editor",
    "https://app.diagrams.net/",
    "https://commonmark.org/help/",
]


def open_all_urls(url_list, delay=0.5):
    print(f"Opening {len(url_list)} tabs in your default browser...\n")

    for index, url in enumerate(url_list, start=1):
        print(f"[{index}/{len(url_list)}] Opening: {url}")
        webbrowser.open_new_tab(url)
        # Short pause prevents the browser from dropping tabs when opening many at once
        time.sleep(delay)

    print("\nAll URLs launched successfully!")


if __name__ == "__main__":
    open_all_urls(URLS)



"""

How to Run It

1. Save the code above as url_to_test_code.py.
2. Open your terminal or command prompt in that folder.
3. Run:
bash
python url_to_test_code.py
 
(Uses only Python's built-in webbrowser and time modules—no extra pip packages needed.)

 
"""

