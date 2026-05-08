# The Phishing Files
The Phishing Files is a Streamlit based cybersecurity education game that helps players become familiar and practice identifying phishing
and social engineering attacks through interactive case files.

# Overview
The players will review messages, emails, texts and direct messages to determine the suspicious clues in each case. This game is designed
to help build awareness of common phishing tactics such as urgency, fake links, credential theft and suspicious requests for information.

# Features
- Story mode with case difficulty progression, checkpoints, promotions, badges and a final boss case.
- Time Crunch mode a 5 minute timer and randomized case pool
- Score streak multipliers
- Leaderboards for Story mode and Time Crunch
- Feedback and explanations for each case
- A case-file style interface for a more immersive gameplay

# Game modes

# Story mode
Takes players through the original investigation. A player will solve the cases to encounter story checkpoints, earn detective promotions
and beat the final boss.

Scoring: Each correct answer is one point towards the next promotion.

# Time Crunch
This is a faster paced mode where players try to answer as many cases correctly in 5 minutes.

Scoring:
- Easy case = 100 points
- Medium case = 250 points
- Hard case = 500 points
- Streak multiplier up to 5x

This mode is meant to be played after the story mode to provide additional practice and give replay value.

# Learning Goals
This game is made to help players become more aware of phishing and social engineering tactics used in the real world such as:

- Urgent language
- Fake prizes
- Suspicious senderrs
- Unofficial login requests
- Requests for personal information
- Impersonating people or organizations

# Project Structure
- app.py - Main Streamlit application
- data.py - Case dataset

# How to run game
- Bash terminal - python3 -m streamlit run app.py
- Link- https://thephishingfiles.streamlit.app/
