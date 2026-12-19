
# vienna_convention_on_dr_1961_v2.py  
# vienna_diplomatic_relations.py   
"""
articles/vienna_convention_on_dr_1961_v2.py  
 .py of full vienna convention. : 
 
python:
"""





import json
import sys
from pathlib import Path

# Sample data (you can save this dictionary to 'vienna.json' later)
DATA = {
    "1": "Article 1 (Definitions): Defines 'head of the mission', 'diplomatic agent', and 'premises'.",
    "2": "Article 2 (Establishment of Diplomatic Relations): Takes place by mutual consent.",
    "3": "Article 3 (Functions of a Diplomatic Mission): Representing, protecting interests, negotiating, reporting, and promoting friendly relations.",
    "4": "Article 4 (Appointment of the Head of the Mission): Sending State must ensure agrément is given by the receiving State.",
    "5": "Article 5 (Accreditation to Multiple States): Accreditation to more than one State after due notification.",
    "6": "Article 6 (Joint Accreditation): Two or more States may accredit the same person as head of mission.",
}


def load_articles(filepath: str = "vienna.json") -> dict:
    """Loads from an external JSON file if it exists, otherwise uses fallback DATA."""
    path = Path(filepath)
    if path.exists():
        with open(path, "r", encoding="utf-8") as file:
            return json.load(file)
    return DATA


def lookup(query: str, articles: dict) -> str:
    """Finds an exact article by number or searches all articles by keyword."""
    query = query.strip()

    # 1. Exact Article Number Match
    if query.isdigit():
        text = articles.get(query)
        if text:
            return f"Ans: rule/Article no. {query}:\n{text}"
        return f"Ans: Article no. {query} not found."

    # 2. Keyword Search
    matches = [
        f"Ans: rule/Article no. {num}:\n{text}"
        for num, text in articles.items()
        if query.lower() in text.lower()
    ]
    if matches:
        return "\n\n".join(matches)
    return f"No articles matched the keyword '{query}'."


if __name__ == "__main__":
    convention_data = load_articles()

    # Allows quick terminal lookup: `python codeOfConduct.py 3` or `python codeOfConduct.py consent`
    if len(sys.argv) > 1:
        search_term = " ".join(sys.argv[1:])
        print(lookup(search_term, convention_data))
    else:
        # Interactive loop
        while True:
            user_input = input("\nEnter Article # or keyword (or 'q' to quit): ")
            if user_input.lower() == "q":
                break
            print("\n" + lookup(user_input, convention_data))


"""
Would you like me to:
• Generate a downloadable JSON or Python file containing all 53 articles of the 1961 Vienna Convention on Diplomatic Relations
• Build a simple web interface (using Streamlit or Flask) instead of a terminal script
• Adapt the script for a different Vienna Convention (such as the Law of Treaties or Road Traffic)

"""
