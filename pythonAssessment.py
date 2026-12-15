"""pythonAssessment.py

Text analysis toolkit for a news article.

Tasks:
    1. Count occurrences of a specific word
    2. Identify the most common word
    3. Calculate the average word length
    4. Count paragraphs (blocks separated by empty lines)
    5. Count sentences (ended by . ! or ?)
"""

import re
from collections import Counter

ARTICLE = """ACME Inc. Unveils Revolutionary Apple Pie Machine, Transforming Baking with Automation

ACME Inc., a leading innovator in culinary technology, has launched a groundbreaking new device that promises to revolutionize the way apple pies are made. Dubbed the “Apple Pie Master,” this machine combines cutting-edge technology with traditional baking techniques to automate the entire pie-making process, ensuring perfect pies every time.

At a press conference held at ACME Inc.'s headquarters in Springfield, the company's CEO, Jane Doe, introduced the Apple Pie Master to an eager audience of journalists, culinary experts, and industry insiders. "Our goal has always been to make cooking and baking accessible and enjoyable for everyone, and with the Apple Pie Master, we are making a giant leap forward," Doe stated.

The Apple Pie Master is designed to simplify the baking process while maintaining the quality and taste of a homemade pie. The machine is equipped with AI-driven sensors that can analyze the quality of ingredients, adjust cooking times, and even replicate intricate baking techniques perfected by master chefs. “This isn't just about saving time; it's about enhancing the baking experience and ensuring consistent results,” Doe explained.

Unpacking the Technology

The heart of the Apple Pie Master lies in its advanced artificial intelligence system. This system is programmed to perform tasks such as peeling and slicing apples, mixing ingredients, and rolling out pie crusts. According to ACME Inc.'s head of product development, Dr. Emily Clark, “The AI not only replicates human actions but learns from each pie made, adjusting its techniques to improve the next one.”

Another innovative feature of the Apple Pie Master is its real-time monitoring capabilities. Cameras and sensors inside the machine provide continuous feedback during the pie-making process, allowing the AI to make micro-adjustments to the temperature and cooking times as needed. This ensures that each pie is baked to golden perfection.

User-Friendly Features

ACME Inc. has designed the Apple Pie Master with user experience in mind. The machine features a sleek, user-friendly interface with pre-programmed settings for different pie recipes. Users can select options for crust type, spice levels, and even the variety of apples they want to use. “We want to cater to all taste preferences, from the traditional to the adventurous,” said marketing director, Tom Nguyen.

The machine also includes a mobile app, allowing users to start the baking process from their smartphones. This app not only controls the machine but also provides users with tips, recipes, and the option to order ingredients directly through ACME Inc.'s partners.

Environmental and Economic Impact

ACME Inc. is also proud of the Apple Pie Master’s environmental credentials. The machine is built from recycled materials and designed to operate with minimal energy consumption. “Sustainability is at the core of all our product designs,” emphasized environmental consultant Lisa Green, who collaborated on the project.

Economically, the Apple Pie Master could have significant implications for both commercial and home bakers. By reducing the time and skill required to make high-quality pies, it opens up new business opportunities for small bakeries and restaurants, and it provides a cost-effective solution for busy consumers who crave homemade desserts without the fuss.

Market Response and Availability

The response to the Apple Pie Master has been overwhelmingly positive. Early adopters and reviewers have praised its ease of use and the quality of the pies it produces. Culinary blogger Mark Spencer commented, “It’s like having a professional baker in your kitchen. The pies are consistently excellent, with perfectly flaky crusts and rich, flavorful fillings.”

ACME Inc. plans to make the Apple Pie Master available online and in select retail stores starting next month. The company has set a competitive price point to make this innovative technology accessible to a broad audience.

The Future of Automated Baking

Looking ahead, ACME Inc. plans to expand its range of automated baking machines. “The Apple Pie Master is just the beginning,” said CEO Jane Doe. “We’re exploring machines for other types of desserts and complex dishes. Our vision is to automate parts of the cooking process without sacrificing the art of cooking.”

The Apple Pie Master from ACME Inc. represents a significant advancement in the field of culinary technology. By automating the process of baking apple pies, this machine not only makes baking more accessible but also sets a new standard for the integration of technology in traditional cooking practices. As more consumers and businesses adopt this technology, it could well redefine our cooking experiences and expectations."""

# Abbreviations whose trailing period should not end a sentence.
ABBREVIATIONS = ("Dr.", "Mr.", "Mrs.", "Ms.", "Prof.", "Inc.", "Ltd.", "Co.", "St.")

WORD_PATTERN = re.compile(r"[A-Za-z0-9]+(?:'[A-Za-z]+)?")


def extract_words(text):
    """Return a list of lowercase words with punctuation and special characters removed."""
    normalized = text.replace("\u2019", "'")  # treat curly apostrophes as straight
    return [word.lower() for word in WORD_PATTERN.findall(normalized)]


def count_specific_word(text, search_word):
    """Return how many times search_word appears in text (case-insensitive, whole word)."""
    target = search_word.strip().lower()
    if not target:
        return 0
    return extract_words(text).count(target)


def identify_most_common_word(text):
    """Return the most common word in text, or None if there are no words."""
    words = extract_words(text)
    if not words:
        return None
    return Counter(words).most_common(1)[0][0]


def calculate_average_word_length(text):
    """Return the average word length as a float (0 for empty text)."""
    words = extract_words(text)
    if not words:
        return 0
    else:
        # Apostrophes are punctuation, so they don't count toward length.
        total_letters = sum(len(word.replace("'", "")) for word in words)
        return total_letters / len(words)


def count_paragraphs(text):
    """Return the number of paragraphs (blocks separated by empty lines); minimum 1."""
    blocks = [block for block in re.split(r"\n\s*\n", text.strip()) if block.strip()]
    return max(len(blocks), 1)


def count_sentences(text):
    """Return the number of sentences ending in . ! or ?; minimum 1."""
    cleaned = text.strip()
    if not cleaned:
        return 1
    for abbreviation in ABBREVIATIONS:
        cleaned = cleaned.replace(abbreviation, abbreviation[:-1])
    # A sentence end is . ! or ? (optionally followed by closing quotes/brackets)
    # and then whitespace or the end of the text.
    endings = re.findall(r"[.!?]+[\"'\u201d\u2019)\]]*(?=\s|$)", cleaned)
    return max(len(endings), 1)


def main():
    print("=== News Article Text Analysis ===\n")

    print(f"Most common word: {identify_most_common_word(ARTICLE)}")
    print(f"Average word length: {calculate_average_word_length(ARTICLE):.2f}")
    print(f"Number of paragraphs: {count_paragraphs(ARTICLE)}")
    print(f"Number of sentences: {count_sentences(ARTICLE)}\n")

    # Keep asking for words to count until the user types 'quit'.
    search_word = input("Enter a word to count (or 'quit' to exit): ").strip()
    while search_word.lower() != "quit":
        if search_word:
            count = count_specific_word(ARTICLE, search_word)
            print(f"Occurrences of '{search_word}': {count}\n")
        else:
            print("Please enter a word, or type 'quit' to exit.\n")
        search_word = input("Enter a word to count (or 'quit' to exit): ").strip()

    print("Goodbye!")


if __name__ == "__main__":
    main()
