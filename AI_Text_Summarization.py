
#pip install transformers torch



from transformers import pipeline

# Step 1: Load the pretrained summarization model
print("Loading AI summarization model...")

summarizer = pipeline(
    "summarization",
    model="sshleifer/distilbart-cnn-12-6"
)

# Step 2: Get input text from the user
text = input("\nEnter a paragraph to summarize:\n")

# Step 3: Check input
if len(text.strip()) == 0:
    print("Please enter some text.")

else:
    # Step 4: Generate summary
    summary = summarizer(
        text,
        max_length=100,
        min_length=20,
        do_sample=False
    )

    # Step 5: Display result
    print("\n========== AI SUMMARY ==========")
    print(summary[0]["summary_text"])

    print("\n========== COMPLETED ==========")
