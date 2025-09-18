Project Report: తెలుగు సామెతల ఖజానా (Telugu Proverbs Treasury)
1.1. Team Information
Team Name: Team Corpus Crew

Team Members:

Rishiraj Kanukuntla: Frontend, AI/ML Integration

Shanmukha Datta Vydyula: Backend, Database, Deployment

Samiksha M S: Documentation, Outreach

Anam Urwa: Documentation

1.2. Application Overview
Application Name: తెలుగు సామెతల ఖజానా (Telugu Proverbs Treasury)

Core Mission: Our project addresses the gradual decline of oral traditions by creating a digital archive for Telugu proverbs (సామెతలు). The "Corpus Collection Engine" is an engaging, user-friendly Streamlit application that allows native Telugu speakers to submit, view, and share proverbs, effectively preserving cultural wisdom for future generations while building a high-quality dataset for AI.

MVP Scope & Low-Bandwidth Strategy: The Minimum Viable Product (MVP), built in one week, allows users to submit a proverb, its meaning, and an optional context. The app features a public gallery of all submissions. Our low-bandwidth strategy focuses on a text-first design, efficient server-side data loading with Streamlit's caching, and no heavy client-side frameworks, ensuring the app is fast and accessible even on slow internet connections.

1.3. AI Integration Details
AI Feature: The core AI feature is automated, thematic classification of user-submitted proverbs.

Model Used: We utilized a pre-trained, multilingual zero-shot classification model from Hugging Face: joeddav/xlm-roberta-large-xnli. This model is capable of understanding text and classifying it against a set of candidate labels without prior training on that specific task.

Implementation:

When a user submits a proverb and its meaning, the combined text is passed to our classify_proverb function.

The function uses the Hugging Face pipeline to classify the text against a predefined list of English themes (e.g., "Family," "Morality," "Hard Work").

The model returns the most likely theme. We then map this English theme to its corresponding Telugu label (e.g., "Family" -> "కుటుంబం").

This Telugu category label is saved alongside the proverb in our MongoDB database, enriching the dataset automatically.

1.4. Technical Architecture & Development
Frontend: Streamlit (for rapid, Python-native UI development).

Backend & AI: Python 3.9. The AI classification is handled by the Hugging Face transformers library.

Database: MongoDB Atlas, a scalable and robust NoSQL database, to store the proverb submissions.

Deployment: The application is hosted on Hugging Face Spaces, which provides a seamless deployment pipeline, secret management for our database URI, and the necessary computational resources.

Version Control: Git, with the repository hosted on Huggingface Spaces.
Link: https://vsdatta-telugu-proverb-app.hf.space
GitLab repo link: https://code.swecha.org/Rishiraj/ai_project_streamlit

1.5. User Testing & Feedback (Week 2)
Methodology:

Recruitment: We recruited 3 beta testers from our respective families.

Tasking: Testers were given the app's URL and asked to perform key tasks: (1) Submit at least two proverbs. (2) Test the app on both Wi-Fi and mobile data. (3) Report any bugs, usability issues, or suggestions via a Google Form.