#pip install pypdf scikit-learn

from pypdf import PdfReader

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# Read PDF document
def read_pdf(file_path):

    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:

        page_text = page.extract_text()

        if page_text:
            text += page_text + " "

    return text


# Split document into sentences
def split_text(text):

    sentences = text.replace("\n", " ").split(".")

    sentences = [
        sentence.strip()
        for sentence in sentences
        if len(sentence.strip()) > 10
    ]

    return sentences


# Find the most relevant answer
def get_answer(question, sentences):

    if not sentences:
        return "No readable content found in PDF."

    vectorizer = TfidfVectorizer()

    all_text = sentences + [question]

    vectors = vectorizer.fit_transform(all_text)

    similarity = cosine_similarity(
        vectors[-1],
        vectors[:-1]
    )

    best_index = similarity.argmax()

    best_score = similarity[0, best_index]

    if best_score < 0.05:
        return "Sorry, I could not find a relevant answer in the PDF."

    return sentences[best_index]


# Main program
print("===== PDF AI CHATBOT =====")

file_path = input("Enter PDF file path: ")

try:

    # Extract PDF text
    document = read_pdf(file_path)

    # Split into sentences
    sentences = split_text(document)

    print("\nPDF loaded successfully!")

    print("Total sentences:", len(sentences))

    print("\nAsk questions about the PDF.")
    print("Type 'exit' to stop.")

    while True:

        question = input("\nYou: ")

        if question.lower() == "exit":
            print("Chatbot: Goodbye!")
            break

        answer = get_answer(question, sentences)

        print("\nChatbot:", answer)

except Exception as error:

    print("Error:", error)
