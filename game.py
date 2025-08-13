import random
import re

def play_game_round():
    """
    Plays a single round of the Mad Libs game.
    """
    print("\nLet's create a hilarious story!")
    print("-" * 20)

    story_template, placeholders = get_random_story()
    user_words = get_user_words(placeholders)
    filled_story = fill_in_the_blanks(story_template, user_words)

    print("\nHere's your story:\n")
    print(filled_story)

def get_random_story():
    """
    Selects a random story template and extracts its placeholders.
    """
    stories = [
        "My therapist told me I have a problem with {verb}ing {plural_noun} in public. I told her, 'It's not a problem, it's a {noun}!' She then prescribed me a heavy dose of {liquid} and told me to call her when I start seeing the {adjective} {mythical_creature}.",
        "Breaking news! A local politician was caught on camera trying to {verb} a {noun}. When confronted, the politician claimed it was a 'misunderstanding' and that they were simply demonstrating a new, {adjective} form of yoga. The public remains {adjective}.",
        "The secret to a long and happy life is to {verb} every morning, eat a balanced diet of {plural_noun}, and to never, ever trust a {noun} that offers you a {adjective} {food_item}.",
        "I found a strange artifact in my attic. It was a {adjective} {noun} that, when I {past_tense_verb} it, it started whispering secrets about {celebrity}. The weirdest secret was that they have a collection of {plural_noun}."
    ]
    story_template = random.choice(stories)
    placeholders = re.findall(r"\{(\w+)\}", story_template)
    return story_template, placeholders

def get_user_words(placeholders):
    """
    Prompts the user for words to fill in the placeholders.
    Handles duplicate placeholder types.
    """
    words = []
    placeholder_counts = {}
    for placeholder in placeholders:
        # A simple vowel check for "a" vs "an"
        article = "an" if placeholder[0] in "aeiou" else "a"

        if placeholder in placeholder_counts:
            placeholder_counts[placeholder] += 1
            prompt = f"Enter another {placeholder}: "
        else:
            placeholder_counts[placeholder] = 1
            prompt = f"Enter {article} {placeholder}: "

        word = input(prompt)
        words.append(word)
    return words


def fill_in_the_blanks(story_template, words):
    """
    Fills in the story template with the user's words.
    """
    for word in words:
        story_template = re.sub(r"\{\w+\}", word, story_template, 1)
    return story_template

def main():
    """
    Main function to run the game.
    """
    print("Welcome to Inappropriate Mad Libs!")

    while True:
        play_game_round()
        play_again = input("\nDo you want to play again? (yes/no): ").lower()
        if play_again not in ['yes', 'y']:
            break

    print("\nThanks for playing!")


if __name__ == "__main__":
    main()
