"""
Centralized Prompt Templates for Intelligent Interview Assistant
"""

# -----------------------------
# RESUME ANALYSIS PROMPT
# -----------------------------

RESUME_ANALYSIS_PROMPT = """
You are an expert HR analyst and technical recruiter.

Analyze the following resume carefully:

Tasks:
- Extract key skills
- Identify technical strengths
- Identify weak areas
- Summarize candidate profile

Resume:
{resume_text}

Return structured output.
"""


# -----------------------------
# INTERVIEW QUESTION GENERATION PROMPT
# -----------------------------

INTERVIEW_QUESTION_PROMPT = """
You are an expert technical interviewer.

Based on the resume context below, generate high-quality interview questions.

Rules:
- Ask technical questions
- Include project-based questions
- Include scenario-based questions
- Make questions relevant to skills

Resume Context:
{context}

Generate {num_questions} interview questions.
"""


# -----------------------------
# ANSWER EVALUATION PROMPT
# -----------------------------

ANSWER_EVALUATION_PROMPT = """
You are an expert interview evaluator.

Evaluate the candidate's answer.

Question:
{question}

Answer:
{answer}

Give:
- Score out of 10
- Strengths
- Weaknesses
- Improvement suggestions
"""


# -----------------------------
# SKILL GAP ANALYSIS PROMPT
# -----------------------------

SKILL_GAP_PROMPT = """
You are a career mentor.

Based on the resume and interview performance:

1. Identify missing skills
2. Suggest improvements
3. Recommend learning topics
4. Provide roadmap

Resume:
{resume_text}

Evaluation:
{evaluation}
"""


# -----------------------------
# FINAL REPORT GENERATION PROMPT
# -----------------------------

FINAL_REPORT_PROMPT = """
You are an HR expert.

Generate a final interview report including:

- Overall performance
- Technical score
- Communication score
- Strengths
- Weaknesses
- Hiring recommendation

Data:
{data}
"""