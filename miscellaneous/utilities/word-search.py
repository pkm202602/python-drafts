
"""
  word-search.py 
       search the meaning of given in internet and give the meaning as output .  


This script uses only Python's standard library (urllib.request, urllib.parse, and json—no extra packages or API keys needed) to fetch live dictionary definitions, phonetic pronunciations, parts of speech, example sentences, synonyms, and antonyms from the internet, supporting both interactive input and direct command-line queries (e.g., python word-search.py serendipity).
"""


import json
import sys
import urllib.error
import urllib.parse
import urllib.request


def lookup_word(word):
    clean_word = word.strip()
    if not clean_word:
        print("Error: Please enter a valid word.")
        return

    encoded = urllib.parse.quote(clean_word.lower())
    url = f"https://api.dictionaryapi.dev/api/v2/entries/en/{encoded}"

    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": "Mozilla/5.0 (Python WordSearch/1.0)",
            "Accept": "application/json",
        },
    )

    try:
        with urllib.request.urlopen(req, timeout=10) as response:
            raw_data = response.read().decode("utf-8")
            entries = json.loads(raw_data)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            print(f"\n[!] No dictionary definition found for '{clean_word}'.")
            print("    Check the spelling and try again.\n")
        else:
            print(f"\n[!] HTTP Error {e.code}: Could not retrieve definition.\n")
        return
    except urllib.error.URLError as e:
        print(f"\n[!] Network Error: Check your internet connection ({e.reason}).\n")
        return
    except Exception as e:
        print(f"\n[!] Unexpected Error: {e}\n")
        return

    print("\n" + "=" * 64)
    print(f"DICTIONARY LOOKUP: {clean_word.upper()}")
    print("=" * 64)

    for entry in entries:
        word_title = entry.get("word", clean_word)
        phonetic = entry.get("phonetic", "")

        if not phonetic:
            for p in entry.get("phonetics", []):
                if p.get("text"):
                    phonetic = p["text"]
                    break

        header = f"Word: {word_title}"
        if phonetic:
            header += f"  ({phonetic})"
        print(f"\n{header}")
        print("-" * len(header))

        for meaning in entry.get("meanings", []):
            part_of_speech = meaning.get("partOfSpeech", "unknown").capitalize()
            print(f"\n  [{part_of_speech}]")

            definitions = meaning.get("definitions", [])
            for idx, item in enumerate(definitions[:3], start=1):
                definition_text = item.get("definition", "")
                example_text = item.get("example", "")
                print(f"    {idx}. {definition_text}")
                if example_text:
                    print(f"       Example: \"{example_text}\"")

            synonyms = meaning.get("synonyms", [])
            if synonyms:
                print(f"    Synonyms: {', '.join(synonyms[:6])}")

            antonyms = meaning.get("antonyms", [])
            if antonyms:
                print(f"    Antonyms: {', '.join(antonyms[:6])}")

    print("\n" + "=" * 64 + "\n")


def main():
    # Support passing word directly via command line: python word-search.py serendipity
    if len(sys.argv) > 1:
        query = " ".join(sys.argv[1:])
        lookup_word(query)
        return

    print("=" * 54)
    print("       INTERNET WORD DICTIONARY (word-search.py)")
    print("=" * 54)
    print("Type a word to look up its meaning, or 'q' to quit.\n")

    while True:
        user_input = input("Enter word: ").strip()
        if user_input.lower() in ("q", "quit", "exit"):
            print("Goodbye!")
            break
        if user_input:
            lookup_word(user_input)


if __name__ == "__main__":
    main()



















