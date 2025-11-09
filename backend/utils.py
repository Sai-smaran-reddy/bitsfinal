import google.generativeai as genai
import os

def analyze_with_gemini(git_url):
    """
    Calls Gemini 2.5 Flash to analyze a repo (mocked with URL only for demo).
    You can later extend it to read files from the repo and send code snippets.
    """
    genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))
    model = genai.GenerativeModel("gemini-2.5-flash")

    prompt = f"""
    You are a codebase analysis agent.
    Analyze the repository at URL: {git_url}.
    Give a short summary about dependencies, code structure, and any issues.
    Output in 5–6 lines.
    """

    response = model.generate_content(prompt)
    return response.text
