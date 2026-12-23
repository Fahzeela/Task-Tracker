# Task-Tracker
A beginner - friendly project repository created to track daily tasks and practice basic software development concepts as part of my internship.

# About Me 
Name: Fahzeela
Position: AI/ML Intern

# Internship Goal
Through this internship, 
I aim  to improve my programming skills in AI/ML, understand software development.
Gain practical experience in real-world projects.
Explore how AI can automate tasks and improve everyday activities.
Strengthen my logical thinking, creativity, problem solving, and especially communication skill.
Build my confidence to work effectively in a professional environment.

# Problem 6: API key passed through URL query parameter

1. Line or function:

`def summary(key: str):`

2. What is wrong:

The API key is passed through the URL using `?key=...`. URLs can be saved in browser history and server logs.

3. Why it matters:

Someone might see or steal the API key and use it without permission.

4. How I would fix it:

Send the API key through a request header instead of the URL. For example, use the `X-API-Key` header in FastAPI and read the key from that header.