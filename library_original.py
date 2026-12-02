
import re
from difflib import SequenceMatcher, get_close_matches
import random


# =====================================================
# GROUP 25 - SIMPLE LIBRARY BOOK CHECKER
# =====================================================

# 1. BOOK CATEGORIES AND BOOK TITLES

categories = {
    "Historical": [
        "Things Fall Apart",
        "Half of a Yellow Sun",
        "The Diary of a Young Girl",
        "The Gods Are Not to Blame"
    ],

    "Emotional and Romance": [
        "Purple Hibiscus",
        "Love in Tokyo",
        "Love in Paris",
        "Love and Peace"
    ],

    "Medical and Health": [
        "The Human Body Book",
        "The Brain Book",
        "The Complete Human Body"
    ],

    "Adventure": [
        "Treasure Island",
        "Around the World in Eighty Days",
        "The Jungle Book"
    ],

    "Mystery and Crime": [
        "The Hound of the Baskervilles",
        "The Adventures of Sherlock Holmes",
        "Murder on the Orient Express"
    ],

    "Educational and Self-development": [
        "Rich Dad Poor Dad",
        "Atomic Habits",
        "The 7 Habits of Highly Effective Teens"
    ]
}


# 2. BOOK AUTHORS

authors = {
    "Things Fall Apart": "Chinua Achebe",
    "Half of a Yellow Sun": "Chimamanda Ngozi Adichie",
    "The Diary of a Young Girl": "Anne Frank",
    "The Gods Are Not to Blame": "Ola Rotimi",

    "Purple Hibiscus": "Chimamanda Ngozi Adichie",
    "Love in Tokyo": "Sample title",
    "Love in Paris": "Sample title",
    "Love and Peace": "Sample title",

    "The Human Body Book": "Steve Parker",
    "The Brain Book": "Rita Carter",
    "The Complete Human Body": "Alice Roberts",

    "Treasure Island": "Robert Louis Stevenson",
    "Around the World in Eighty Days": "Jules Verne",
    "The Jungle Book": "Rudyard Kipling",

    "The Hound of the Baskervilles": "Arthur Conan Doyle",
    "The Adventures of Sherlock Holmes": "Arthur Conan Doyle",
    "Murder on the Orient Express": "Agatha Christie",

    "Rich Dad Poor Dad": "Robert Kiyosaki",
    "Atomic Habits": "James Clear",
    "The 7 Habits of Highly Effective Teens": "Sean Covey"
}


# 3. BOOK LOCATIONS

locations = {
    "Things Fall Apart": ("A", 1, 1),
    "Half of a Yellow Sun": ("A", 1, 2),
    "The Diary of a Young Girl": ("A", 2, 1),
    "The Gods Are Not to Blame": ("A", 2, 2),

    "The Human Body Book": ("A", 3, 1),
    "The Brain Book": ("A", 3, 2),
    "The Complete Human Body": ("A", 4, 1),

    "Treasure Island": ("A", 4, 2),
    "Around the World in Eighty Days": ("A", 5, 1),
    "The Jungle Book": ("A", 5, 2),

    "Purple Hibiscus": ("B", 1, 1),
    "Love in Tokyo": ("B", 1, 2),
    "Love in Paris": ("B", 2, 1),
    "Love and Peace": ("B", 2, 2),

    "The Hound of the Baskervilles": ("B", 3, 1),
    "The Adventures of Sherlock Holmes": ("B", 3, 2),
    "Murder on the Orient Express": ("B", 4, 1),

    "Rich Dad Poor Dad": ("B", 4, 2),
    "Atomic Habits": ("B", 5, 1),
    "The 7 Habits of Highly Effective Teens": ("B", 5, 2)
}


# 4. LIBRARY SECTIONS

sections = {
    "A": [
        "Historical",
        "Medical and Health",
        "Adventure"
    ],

    "B": [
        "Emotional and Romance",
        "Mystery and Crime",
        "Educational and Self-development"
    ]
}


# 5. CATEGORY SEARCH WORDS AND SYNONYMS

category_words = {
    "Historical": [
        "history", "historic", "historical",
        "historian", "past", "ancient",
        "historical fiction"
    ],

    "Emotional and Romance": [
        "emotion", "emotions", "emotional",
        "feeling", "feelings", "love",
        "romance", "romantic", "relationship",
        "affection", "heartfelt",
        "love story", "love stories"
    ],

    "Medical and Health": [
        "medical", "medicine", "medicines",
        "health", "healthy", "healthcare",
        "doctor", "doctors", "wellness",
        "wellbeing", "anatomy"
    ],

    "Adventure": [
        "adventure", "adventures", "adventurous",
        "explore", "exploring", "exploration",
        "journey", "expedition"
    ],

    "Mystery and Crime": [
        "mystery", "mysteries", "mysterious",
        "crime", "criminal", "criminals",
        "detective", "investigation",
        "investigations", "suspense"
    ],

    "Educational and Self-development": [
        "education", "educational", "learning",
        "learn", "study", "studying",
        "self-development", "self development",
        "personal development", "improvement",
        "self-improvement", "motivation",
        "skills", "knowledge", "personal growth"
    ]
}


# 6. GENERAL REQUEST PHRASES

general_phrases = [
    "i want to read",
    "i would like to read",
    "i'd like to read",
    "i wish to read",
    "i feel like reading",
    "i am interested in reading",
    "i'm interested in reading",
    "i need a book",
    "i want a book",
    "i need a story",
    "i want a story",
    "i like reading",
    "help me find",
    "help me choose",
    "can you give me",
    "could you give me",
    "can i get",
    "could i get",
    "may i have",
    "what do you have",
    "what have you got",
    "what books do you have",
    "which books do you have",
    "what kind of books do you have here",
    "which kind of books do you have here",
    "what kind of book do you have",
    "what kind of books do you have",
    "which kind of book do you have",
    "which kind of books do you have",
    "what type of books do you have",
    "which type of books do you have",
    "what type of book do you have",
    "which type of book do you have",
    "what books are available",
    "which books are available",
    "what can i read",
    "what should i read",
    "what do you recommend",
    "what can you recommend",
    "recommend a book",
    "recommend me a book",
    "suggest a book",
    "suggest me a book",
    "give me a story",
    "give me a book",
    "i want something interesting",
    "i need something interesting",
    "show me some books",
    "show me books",
    "find me a book",
    "search for a book",
    "do you have",
    "have you got",
    "have you any",
    "i am looking for",
    "i'm looking for"
]


general_words = [
    "i", "me", "my", "you", "your", "the",
    "a", "an", "to", "for", "of", "in",
    "on", "at", "and", "about", "book",
    "books", "read", "reading", "story",
    "stories", "please", "want", "need",
    "like", "would", "could", "can", "do",
    "does", "have", "got", "give", "get",
    "show", "find", "help", "recommend",
    "suggest", "available", "here", "what",
    "which", "kind", "type", "some", "any",
    "good", "interesting", "something",
    "me", "is", "are", "was", "were"
]


# 7. CREATE THE BOOK DATABASE

all_books = []

for category, titles in categories.items():

    for title in titles:

        section, row, column = locations[title]

        book = {
            "title": title,
            "author": authors[title],
            "category": category,
            "section": section,
            "row": row,
            "column": column
        }

        all_books.append(book)


# 8. TEXT CLEANING FUNCTION

def normalise(text):

    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    text = re.sub(r"\s+", " ", text)

    return text.strip()


# 9. CLEAN NATURAL-LANGUAGE SEARCH

def clean_search(search_text):

    text = search_text.lower()

    for phrase in sorted(general_phrases, key=len, reverse=True):

        text = re.sub(
            r"\b" + re.escape(phrase) + r"\b",
            " ",
            text
        )

    text = re.sub(r"[^a-z0-9\s]", " ", text)

    words = text.split()

    useful_words = [
        word for word in words
        if word not in general_words
    ]

    return " ".join(useful_words)


# 10. FIND CATEGORY MATCHES

def find_categories(search_text):

    text = normalise(search_text)
    found = []

    for category, words in category_words.items():

        for word in words:

            pattern = r"\b" + re.escape(normalise(word)) + r"\b"

            if re.search(pattern, text):

                if category not in found:
                    found.append(category)

                break

    return found


# 11. GET BOOKS FROM CATEGORIES

def get_category_books(selected_categories):

    return [
        book for book in all_books
        if book["category"] in selected_categories
    ]


# 12. DISPLAY CATEGORIES

def display_categories():

    print("\n========== BOOK CATEGORIES ==========")

    for number, category in enumerate(categories, start=1):
        print(f"{number}. {category}")

    print("=====================================")


# 13. DISPLAY ALL BOOKS

def display_books(book_list):

    print("\n========== AVAILABLE BOOKS ==========")

    for number, book in enumerate(book_list, start=1):
        print(f"{number}. {book['title']}")

    print("=====================================")


# 14. DISPLAY SECTION INFORMATION

def display_sections():

    print("\n========== LIBRARY SECTIONS ==========")

    for section, section_categories in sections.items():

        print(f"\nSECTION {section}")

        for category in section_categories:
            print("-", category)

    print("\nEach section has 5 rows and 2 columns.")
    print("=====================================")


# 15. DISPLAY BOOK DETAILS

def display_book_information(book):

    print("\n========== BOOK INFORMATION ==========")

    print("Title:", book["title"])
    print("Author:", book["author"])
    print("Category:", book["category"])
    print("Section:", book["section"])
    print("Row:", book["row"])
    print("Column:", book["column"])

    print("=====================================")

    print("\nL. Locate this book")
    print("S. Select another book")
    print("M. Return to main menu")


# 16. LOCATE A BOOK

def locate_book(book):

    section = book["section"]
    row = book["row"]
    column = book["column"]

    location_code = f"{section}-R{row}-C{column}"

    print("\n========== BOOK LOCATION ==========")

    print("Book:", book["title"])
    print("Section:", section)
    print("Section categories:", ", ".join(sections[section]))
    print("Row:", row)
    print("Column:", column)
    print("Location code:", location_code)

    print("===================================")


# 17. BOOK SELECTION SYSTEM

def browse_books(book_list):

    if not book_list:

        print("\nNo books are available.")
        return

    while True:

        display_books(book_list)

        print("\nEnter the number of the book you want.")
        print("Enter M to return to the main menu.")

        choice = input("\nYour selection: ").strip()

        if choice.lower() == "m":
            return

        if not choice.isdigit():

            print("\nInvalid input. Enter a book number or M.")
            continue

        number = int(choice)

        if number < 1 or number > len(book_list):

            print("\nThat book number does not exist.")
            continue

        selected_book = book_list[number - 1]

        display_book_information(selected_book)

        while True:

            action = input("\nEnter your choice: ").strip().lower()

            if action == "l":

                locate_book(selected_book)

                print("\nPress ENTER to select another book.")
                print("Enter M to return to the main menu.")

                next_action = input("\nYour choice: ").strip().lower()

                if next_action == "":
                    break

                elif next_action == "m":
                    return

                else:
                    print("\nInvalid input. Please try again.")

            elif action == "s":
                break

            elif action == "m":
                return

            else:
                print("\nPlease enter L, S or M.")


# 18. SPELLING SUGGESTIONS


def spelling_suggestions(search_text):

    cleaned = clean_search(search_text)
    cleaned = normalise(cleaned)

    if not cleaned:
        return []

    query_words = [
        word for word in cleaned.split()
        if len(word) >= 3
    ]

    suggestions = []

    # Check individual words in book titles
    for book in all_books:

        title_words = normalise(book["title"]).split()
        best_score = 0

        for query_word in query_words:

            for title_word in title_words:

                score = SequenceMatcher(
                    None,
                    query_word,
                    title_word
                ).ratio()

                if score > best_score:
                    best_score = score

        # Also compare the complete search with the title
        whole_score = SequenceMatcher(
            None,
            cleaned,
            normalise(book["title"])
        ).ratio()

        best_score = max(best_score, whole_score)

        if best_score >= 0.72:

            suggestions.append({
                "type": "book",
                "name": book["title"],
                "score": best_score
            })

    # Check category names and their related words
    for category, words in category_words.items():

        best_score = 0

        terms = [category] + words

        for query_word in query_words:

            for term in terms:

                term_words = normalise(term).split()

                for term_word in term_words:

                    if len(term_word) < 3:
                        continue

                    score = SequenceMatcher(
                        None,
                        query_word,
                        term_word
                    ).ratio()

                    if score > best_score:
                        best_score = score

        if best_score >= 0.72:

            suggestions.append({
                "type": "category",
                "name": category,
                "score": best_score
            })

    # Arrange suggestions by closest match
    suggestions.sort(
        key=lambda item: item["score"],
        reverse=True
    )

    # Remove duplicates
    final_suggestions = []
    seen = set()

    for item in suggestions:

        key = (item["type"], item["name"])

        if key not in seen:
            seen.add(key)
            final_suggestions.append(item)

    return final_suggestions[:6]



# 19. ALLOW READER TO SELECT A SUGGESTION

def choose_suggestion(suggestions):

    if not suggestions:
        return

    print("\nDid you mean any of these?")

    for number, item in enumerate(suggestions, start=1):

        if item["type"] == "book":
            label = "Book"
        else:
            label = "Category"

        print(f"{number}. {item['name']} ({label})")

    print("0. None of these")
    print("M. Return to main menu")

    while True:

        choice = input("\nSelect a suggestion: ").strip().lower()

        if choice == "m":
            return "menu"

        if choice == "0":
            return

        if not choice.isdigit():
            print("Please enter a valid number.")
            continue

        number = int(choice)

        if number < 1 or number > len(suggestions):
            print("That number is not available.")
            continue

        selected = suggestions[number - 1]

        if selected["type"] == "book":

            book = next(
                book for book in all_books
                if book["title"] == selected["name"]
            )

            browse_books([book])

        else:

            result = get_category_books([selected["name"]])
            browse_books(result)

        return


# 20. CATEGORY SELECTION

def choose_categories():

    while True:

        display_categories()

        print("\nChoose one or more categories.")
        print("Example: 1,3 or Historical, Adventure")
        print("Enter M to return to the main menu.")

        choice = input("\nYour choice: ").strip()

        if choice.lower() == "m":
            return

        if not choice:

            print("\nPlease make a selection.")
            continue

        selected = []

        # Check category numbers
        numbers = re.findall(r"\d+", choice)

        category_list = list(categories.keys())

        for number in numbers:

            number = int(number)

            if 1 <= number <= len(category_list):

                category = category_list[number - 1]

                if category not in selected:
                    selected.append(category)

        # Check category names and synonyms
        found = find_categories(choice)

        for category in found:

            if category not in selected:
                selected.append(category)

        if not selected:

            print("\nSorry, no matching category was found.")

            suggestions = spelling_suggestions(choice)

            if suggestions:

                result = choose_suggestion(suggestions)

                if result == "menu":
                    return

            continue

        print("\nSelected categories:")

        for category in selected:
            print("-", category)

        result = get_category_books(selected)

        browse_books(result)

        return


# 21. CHECK IF REQUEST IS GENERAL

def is_general_request(search_text):

    cleaned = clean_search(search_text)

    return cleaned == ""


# 22. BOOK SEARCH

def check_book(search_text):

    search_normal = normalise(search_text)
    cleaned = clean_search(search_text)
    cleaned_normal = normalise(cleaned)

    # First: exact title
    for book in all_books:

        if normalise(book["title"]) == search_normal:
            return [book]

    # Second: partial title
    if cleaned_normal:

        matches = []

        for book in all_books:

            title = normalise(book["title"])

            if (
                cleaned_normal in title
                or title in cleaned_normal
            ):

                matches.append(book)

        if matches:
            return matches

    # Third: exact category or category synonym
    matched_categories = find_categories(search_text)

    if matched_categories:

        return get_category_books(matched_categories)

    # Fourth: general request
    if is_general_request(search_text):
        return None

    # Fifth: spelling suggestions
    suggestions = spelling_suggestions(search_text)

    if suggestions:
        choose_suggestion(suggestions)

    else:
        print("\nSorry, no matching book or category was found.")

    return []


# 23. SEARCH LOOP

def search_loop():

    while True:

        print("\n========== BOOK SEARCH ==========")

        print("You can search using:")
        print("- Book title")
        print("- Category")
        print("- A description of what you want to read")
        print("- A recommendation request")

        print("\nEnter M to return to the main menu.")

        search_text = input("\nWhat are you looking for? ").strip()

        if search_text.lower() == "m":
            return

        if not search_text:

            print("\nPlease enter something to search for.")
            continue

        result = check_book(search_text)

        # General request
        if result is None:

            print("\nWhat would you like to read?")
            choose_categories()
            continue

        # Successful search
        if result:

            print("\nFound", len(result), "matching book(s).")

            browse_books(result)
            return

        # Unsuccessful search
        print("\nPress ENTER to search again.")
        print("Enter M to return to the main menu.")

        again = input("\nYour choice: ").strip().lower()

        if again == "m":
            return

        if again == "":
            continue

        print("\nInvalid input.")


# 24. RECOMMEND A BOOK

def recommend_book():

    print("\n========== BOOK RECOMMENDATION ==========")

    print("Let's help you find something to read.")
    print("\nFirst, choose the type of book you enjoy.")

    display_categories()

    print("\nYou can choose more than one category.")
    print("Enter M to return to the main menu.")

    while True:

        choice = input("\nYour choice: ").strip()

        if choice.lower() == "m":
            return

        selected = []

        numbers = re.findall(r"\d+", choice)
        category_list = list(categories.keys())

        for number in numbers:

            number = int(number)

            if 1 <= number <= len(category_list):

                category = category_list[number - 1]

                if category not in selected:
                    selected.append(category)

        found = find_categories(choice)

        for category in found:

            if category not in selected:
                selected.append(category)

        if not selected:

            print("\nPlease select a valid category.")
            continue

        possible_books = get_category_books(selected)

        # Pick one random book as a recommendation
        recommended = random.choice(possible_books)

        print("\n========== OUR RECOMMENDATION ==========")

        print("We recommend:", recommended["title"])
        print("Author:", recommended["author"])
        print("Category:", recommended["category"])

        print("\nWould you like to:")
        print("1. Select and locate this book")
        print("2. See all books in your selected categories")
        print("3. Get another recommendation")
        print("M. Return to the main menu")

        while True:

            action = input("\nYour choice: ").strip().lower()

            if action == "1":

                browse_books([recommended])
                return

            elif action == "2":

                browse_books(possible_books)
                return

            elif action == "3":
                recommended = random.choice(possible_books)

                print("\nNew recommendation:", recommended["title"])
                print("Author:", recommended["author"])
                print("Category:", recommended["category"])

            elif action == "m":
                return

            else:
                print("Please enter 1, 2, 3 or M.")


# 25. VIEW ALL BOOKS BY SECTION

def view_sections():

    while True:

        display_sections()

        print("\n1. View Section A")
        print("2. View Section B")
        print("M. Return to the main menu")

        choice = input("\nChoose a section: ").strip().lower()

        if choice == "m":
            return

        if choice == "1":

            section_books = [
                book for book in all_books
                if book["section"] == "A"
            ]

            browse_books(section_books)
            return

        elif choice == "2":

            section_books = [
                book for book in all_books
                if book["section"] == "B"
            ]

            browse_books(section_books)
            return

        else:
            print("\nInvalid choice. Please select 1, 2 or M.")


# 26. MAIN MENU

def main():

    while True:

        print("\n")
        print("==========================================")
        print("       GROUP 25 LIBRARY BOOK CHECKER")
        print("==========================================")

        print("1. View all books")
        print("2. Search for a book or category")
        print("3. Choose from book categories")
        print("4. Recommend a book")
        print("5. View library sections")
        print("6. Exit")

        print("==========================================")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":

            browse_books(all_books)

        elif choice == "2":

            search_loop()

        elif choice == "3":

            choose_categories()

        elif choice == "4":

            recommend_book()

        elif choice == "5":

            view_sections()

        elif choice == "6":

            print("\nThank you for using our Library Book Checker.")
            print("We hope to see you again!")
            break

        else:

            print("\nInvalid choice.")
            print("Please select an option from 1 to 6.")


# 27. START THE PROGRAM

if __name__ == "__main__":
    main()
