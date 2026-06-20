from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# ==========================================
# Project 3: AI Recommendation System
# DecodeLabs Internship
# ==========================================

# Course Dataset
courses = [
    "Python for Beginners",
    "Advanced Python Programming",
    "Machine Learning Fundamentals",
    "Deep Learning with TensorFlow",
    "Data Science with Python",
    "Web Development using HTML CSS JavaScript",
    "Java Programming",
    "Cloud Computing Basics",
    "Artificial Intelligence Concepts",
    "Data Analytics with Pandas"
]

# User Input
user_interest = input("Enter your interests: ")

# Combine course descriptions and user interest
all_text = courses + [user_interest]

# ------------------------------------------
# TF-IDF Vectorization
# ------------------------------------------
vectorizer = TfidfVectorizer()

tfidf_matrix = vectorizer.fit_transform(all_text)

# User vector (last row)
user_vector = tfidf_matrix[-1]

# Course vectors (all rows except last)
course_vectors = tfidf_matrix[:-1]

# ------------------------------------------
# Cosine Similarity Calculation
# ------------------------------------------
similarity_scores = cosine_similarity(
    user_vector,
    course_vectors
)

# Convert similarity matrix to array
scores = similarity_scores.flatten()

# Sort scores in descending order
sorted_indices = scores.argsort()[::-1]

# ------------------------------------------
# Display Results
# ------------------------------------------
print("\n" + "=" * 50)
print("AI RECOMMENDATION SYSTEM")
print("=" * 50)

print(f"\nUser Interest: {user_interest}")

print("\nTop 3 Recommended Courses:\n")

for rank, i in enumerate(sorted_indices[:3], start=1):
    print(
        f"{rank}. {courses[i]}"
        f"\n   Similarity Score: {scores[i]:.3f}\n"
    )

print("=" * 50)
print("Recommendation Process Completed")
print("=" * 50)