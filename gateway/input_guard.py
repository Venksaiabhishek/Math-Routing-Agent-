import re

def is_math_query(text):
    math_regex = r"^[\d\s+\-*/^=().xXyY]+$"
    has_digit = bool(re.search(r"\d", text))
    has_symbol = bool(re.search(r"[+\-*/=^]", text))
    return bool(re.match(math_regex, text.strip())) and (has_digit or has_symbol)

def is_allowed_topic(text, allowed_topics=None):
    if allowed_topics is None:
        allowed_topics = ["algebra", "arithmetic", "geometry", "calculus", "matrix", "trigonometry"]
    return any(topic in text.lower() for topic in allowed_topics)

def validate_input(user_input):
    user_input = user_input.strip()
    if not user_input:
        return "Please enter a question."
    if len(user_input) > 200:
        return "Your question is too long. should be less than 200 words"
    banned_words = ["politics", "religion", "hate", "kill", "sex", "nsfw"]
    if any(bad in user_input.lower() for bad in banned_words):
        return "This platform is for educational use only. Please ask a math-related question."
    if not (is_math_query(user_input) or is_allowed_topic(user_input)):
        return "This AI only handles math-related topics like algebra, geometry, or arithmetic."
    return None
