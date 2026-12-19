# vienna_convention_on_dr_1961.py  
# vienna_diplomatic_relations.py   
"""
articles/vienna_convention_on_dr_1961.py  
 .py of full vienna convention. : 

codeOfConduct.py       #vienna convention. 
what is rule no 2? 
what is rule no 3?
what is rule no 4? 
what is rule no 5? 
what is rule no 6? 
Ans:
rule/Article no. 2:
lorem ipsum. 

Here is a Python script (codeOfConduct.py) structured to look up articles from the Vienna Convention on Diplomatic Relations (1961) (the most commonly referenced Vienna Convention regarding diplomatic rules and conduct).
Because the full convention has 53 articles, this script includes Articles 1 through 6 in full, with a scalable dictionary structure so you can easily paste in the remaining articles, and an interactive prompt to answer your questions.
python:
"""
# codeOfConduct.py
# Vienna Convention on Diplomatic Relations (1961)

vienna_convention = {
    1: (
        "Article 1 (Definitions):\n"
        "Defines key terms used in the Convention, including 'head of the mission', "
        "'members of the mission', 'members of the diplomatic staff', 'diplomatic agent', "
        "and 'premises of the mission'."
    ),
    2: (
        "Article 2 (Establishment of Diplomatic Relations):\n"
        "The establishment of diplomatic relations between States, and of permanent "
        "diplomatic missions, takes place by mutual consent."
    ),
    3: (
        "Article 3 (Functions of a Diplomatic Mission):\n"
        "1. The functions of a diplomatic mission consist, inter alia, in:\n"
        "   (a) Representing the sending State in the receiving State;\n"
        "   (b) Protecting in the receiving State the interests of the sending State "
        "and of its nationals, within the limits permitted by international law;\n"
        "   (c) Negotiating with the Government of the receiving State;\n"
        "   (d) Ascertaining by all lawful means conditions and developments in the "
        "receiving State, and reporting thereon to the Government of the sending State;\n"
        "   (e) Promoting friendly relations between the sending State and the receiving "
        "State, and developing their economic, cultural and scientific relations.\n"
        "2. Nothing in the present Convention shall be construed as preventing the "
        "performance of consular functions by a diplomatic mission."
    ),
    4: (
        "Article 4 (Appointment of the Head of the Mission):\n"
        "1. The sending State must make certain that the agrément of the receiving State "
        "has been given for the person it proposes to accredit as head of the mission to that State.\n"
        "2. The receiving State is not obliged to give reasons to the sending State for a "
        "refusal of agrément."
    ),
    5: (
        "Article 5 (Accreditation to Multiple States):\n"
        "1. The sending State may, after it has given due notification to the receiving States "
        "concerned, accredit a head of mission or assign any member of the diplomatic staff, "
        "as the case may be, to more than one State, unless there is express objection by any "
        "of the receiving States.\n"
        "2. If the sending State accredits a head of mission to one or more other States it may "
        "establish a diplomatic mission headed by a chargé d'affaires ad interim in each State "
        "where the head of mission has not his permanent seat.\n"
        "3. A head of mission or any member of the diplomatic staff of the mission may act as "
        "representative of the sending State to any international organization."
    ),
    6: (
        "Article 6 (Joint Accreditation):\n"
        "Two or more States may accredit the same person as head of mission to another State, "
        "unless objection is offered by the receiving State."
    ),
    # Add Articles 7 through 53 here following the same integer: string format
}


def get_article(article_number: int) -> str:
    """Fetches the requested article from the dictionary."""
    text = vienna_convention.get(article_number)
    if text:
        return f"Ans: rule/Article no. {article_number}:\n{text}\n"
    return f"Ans: rule/Article no. {article_number} is not yet added to the database.\n"


def main():
    print("--- Vienna Convention Code of Conduct Lookup ---")

    # Automated answers to your specific questions (Rules 2 to 6)
    questions = [2, 3, 4, 5, 6]
    for q in questions:
        print(f"What is rule no {q}?")
        print(get_article(q))
        print("-" * 50)

    # Interactive mode for further queries
    while True:
        user_input = input("Enter an Article number to look up (or 'q' to quit): ").strip()
        if user_input.lower() == 'q':
            break
        if user_input.isdigit():
            print("\n" + get_article(int(user_input)))
        else:
            print("Please enter a valid number.\n")


if __name__ == "__main__":
    main()



"""

How it works:

1. Data Structure: Uses a Python dictionary (vienna_convention) where the keys are integers representing the article numbers and the values are the text of the rules.
2. Pre-answered Queries: When you run the script, it automatically prints out the questions and answers for Articles 2, 3, 4, 5, and 6 in your requested format (Ans: rule/Article no. X: ...).
3. Interactive Mode: After printing those answers, it allows you to type any article number into the terminal to query it directly.
Please let me know:
• Which specific Vienna Convention you need (e.g., Diplomatic Relations 1961, Law of Treaties 1969, Road Traffic 1968, or Consular Relations 1963)
• Whether you want the remaining articles formatted into a downloadable JSON or Python file
I can generate the complete dataset for you.
"""




"""
If I were building this script for long-term use or a larger legal dataset, I would separate the legal text from the Python code and add keyword search so you don't have to memorize article numbers.

1. Store the Articles in a Separate JSON File

Keeping 50+ articles inside a .py file makes the code hard to read and edit. Moving the text into a vienna_convention.json file keeps your logic clean and makes updating rules much easier.

2. Add Keyword Search

Users rarely remember exact article numbers when looking up rules. Adding a simple text filter lets you type words like "immunities", "consular", or "consent" to find every matching article automatically.

3. Add Command-Line Arguments

Instead of always opening an interactive loop, using Python's built-in argparse module lets you check a rule in one quick terminal command (e.g., python codeOfConduct.py 3).

Upgraded Example (codeOfConduct.py)

Here is how the upgraded script looks with keyword search and command-line support built in:
python:



"""

