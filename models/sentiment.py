def analyze_sentiment(feedback):

    positive_words = [
        "good", "great", "excellent",
        "happy", "love", "amazing"
    ]

    negative_words = [
        "bad", "poor", "worst",
        "hate", "disappointed", "terrible"
    ]

    text = feedback.lower()

    positive_count = sum(
        word in text for word in positive_words
    )

    negative_count = sum(
        word in text for word in negative_words
    )

    if positive_count > negative_count:
        return "Positive"

    elif negative_count > positive_count:
        return "Negative"

    else:
        return "Neutral"