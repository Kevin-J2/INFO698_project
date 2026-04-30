import streamlit as st
import streamlit.components.v1 as components
import json
import time
import random
from collections import Counter
from datetime import datetime
from pathlib import Path
from data import all_messages

st.set_page_config(page_title="The Phishing Files", page_icon="🕵️", layout="wide")

STORY_MODE_CASES = all_messages[:30]
TIME_CRUNCH_CASES = all_messages

# ---------- BOSS CASE ----------
boss_case = {
    "id": 999,
    "type": "email",
    "sender_name": "School District Security Office",
    "sender": "security-update@schooldistrict-alerts.com",
    "subject": "Urgent: District Account Security Review Required",
    "time": "7:42 AM",
    "message": """
We detected unusual login activity affecting multiple student accounts.

To prevent temporary suspension, all students must complete a security verification today.

Please review your account activity and confirm your credentials here:
schooldistrict-verify-login.com

Failure to complete this review today may result in restricted access to classroom systems.
""",
    "difficulty": "boss",
    "label": "phishing",
    "question": "What is the biggest suspicious clue in this final boss case?",
    "options": [
        "It mentions account security",
        "It creates urgency and uses a non-official verification website",
        "It was sent early in the morning",
        "It talks about student accounts"
    ],
    "correct_option": "It creates urgency and uses a non-official verification website",
    "explanation": "This message uses fear and urgency while directing the user to a suspicious domain that does not match the official school district domain."
}

# ---------- STORY / TEAM CHATTER ----------
story_events = {
    0: {
        "title": "Mission Briefing",
        "team": "Command",
        "good": "A wave of suspicious messages has been reported. Start with the early cases and build your instincts.",
        "mid": "A wave of suspicious messages has been reported. Stay sharp and trust the clues, not the appearance.",
        "low": "A wave of suspicious messages has been reported. Go slowly and examine each message carefully."
    },
    5: {
        "title": "Team Update",
        "team": "Intel Unit",
        "good": "Nice work, Detective. You’re catching the obvious bait. Attackers are shifting toward prize scams and fake rewards.",
        "mid": "We’re seeing fake prize offers and urgent texts. Watch for pressure tactics and suspicious links.",
        "low": "The attackers are using easy reward scams to lure people in. Focus on prizes, urgency, and requests for private info."
    },
    10: {
        "title": "Field Report",
        "team": "Threat Analysis",
        "good": "You’re reading the signs well. The next messages may look more official and convincing.",
        "mid": "These next cases may look more legitimate. Pay close attention to sender addresses and domains.",
        "low": "The next attacks are more convincing. Slow down and inspect who sent the message and where links go."
    },
    15: {
        "title": "Ops Check-In",
        "team": "Response Team",
        "good": "Strong progress. Attackers are now impersonating teachers, classmates, and trusted services.",
        "mid": "We’re seeing impersonation attempts. Trusted names do not always mean trusted messages.",
        "low": "The attackers are pretending to be people you know. A familiar name is not proof that a message is safe."
    },
    20: {
        "title": "High Alert",
        "team": "Security Operations",
        "good": "You’re close to cracking the pattern. The final cases use more realistic language and stronger social engineering.",
        "mid": "High alert. Messages may now sound professional and urgent at the same time.",
        "low": "These final attackers are using realistic wording to make scams feel normal. Check links and requests very carefully."
    },
    25: {
        "title": "Final Warning",
        "team": "Command",
        "good": "Excellent work so far. A final high-level phishing attempt may be waiting ahead.",
        "mid": "Stay focused. A more advanced phishing attempt may be coming.",
        "low": "One last wave remains. Don’t rush now — the most convincing scams often appear at the end."
    },
    30: {
        "title": "Boss Encounter",
        "team": "Command",
        "good": "You’ve made it to the final threat. This message is designed to look highly official. Trust your training.",
        "mid": "Final case ahead. The attackers are using authority, urgency, and realistic branding together.",
        "low": "This is the most dangerous message yet. Breathe, inspect the clues, and trust the process."
    }
}

# ---------- PAGE STYLING ----------
st.markdown(
    """
    <style>
        .stApp {
            background-color: #f4f1ea;
        }

        .game-title {
            font-size: 42px;
            font-weight: 800;
            color: #3b2f22;
            text-align: center;
            margin-bottom: 8px;
        }

        .game-subtitle {
            font-size: 18px;
            color: #5a4a3a;
            text-align: center;
            margin-bottom: 20px;
        }

        .score-box {
            font-size: 22px;
            font-weight: bold;
            color: #4b3b28;
            margin-top: 20px;
            text-align: center;
        }

        .rank-box {
            background-color: #fff8e7;
            border: 2px solid #8b6f47;
            border-radius: 14px;
            padding: 18px;
            margin-top: 20px;
            text-align: center;
            color: #4b3b28;
            font-size: 20px;
            font-weight: bold;
        }

        div[data-testid="stCheckbox"] {
            background: #fffaf0;
            border: 1px solid #b79b72;
            border-radius: 10px;
            padding: 6px 10px;
            margin-bottom: 4px;
        }

        div[data-testid="stCheckbox"] label {
            font-size: 16px !important;
            color: #3b2f22 !important;
            font-weight: 500;
        }

        .answers-shell {
            background: #d8b98b;
            border: 2px solid #8b6f47;
            border-radius: 10px;
            padding: 12px;
            box-shadow: 0 6px 16px rgba(0,0,0,0.18);
            margin-top: 2px;
        }

        .answers-paper {
            background: #f4ecd8;
            border: 1px solid #a98a62;
            border-radius: 8px;
            padding: 12px;
        }

        .answers-title {
            font-size: 18px;
            font-weight: bold;
            color: #3b2f22;
            margin-bottom: 6px;
        }

        .answers-subtitle {
            font-size: 14px;
            color: #5b4630;
            margin-bottom: 0;
            line-height: 1.45;
        }
    </style>
    """,
    unsafe_allow_html=True,
)

# ---------- HELPER FUNCTIONS ----------
def get_badge(score):
    if score >= 31:
        return 5, "🏆 Lead Detective"
    elif score >= 24:
        return 4, "🕵️ Master Detective"
    elif score >= 18:
        return 3, "🔍 Senior Detective"
    elif score >= 12:
        return 2, "🧩 Junior Detective"
    elif score >= 6:
        return 1, "🪪 Rookie Detective"
    else:
        return 0, "📘 Trainee"


def get_next_badge_info(score):
    milestones = [
        (6, "🪪 Rookie Detective"),
        (12, "🧩 Junior Detective"),
        (18, "🔍 Senior Detective"),
        (24, "🕵️ Master Detective"),
        (31, "🏆 Lead Detective"),
    ]
    for threshold, name in milestones:
        if score < threshold:
            return threshold, name, threshold - score
    return None, "Max Rank Reached", 0


def get_performance_tier(score, completed):
    if completed <= 0:
        return "mid"
    ratio = score / completed
    if ratio >= 0.8:
        return "good"
    if ratio >= 0.5:
        return "mid"
    return "low"


def render_story_event(index, score, completed):
    event = story_events[index]
    tier = get_performance_tier(score, completed)
    message = event[tier]

    html = f"""
    <html>
    <body style="margin:0; padding:0; font-family:Arial, sans-serif; background:transparent;">
        <div style="
            background-color: #fffdf6;
            border: 2px solid #8b6f47;
            border-radius: 14px;
            padding: 18px;
            color: #4b2e1f;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        ">
            <div style="font-size: 24px; font-weight: bold; margin-bottom: 6px;">
                {event['title']}
            </div>
            <div style="font-size: 14px; font-weight: bold; color: #6a583f; margin-bottom: 10px;">
                {event['team']}
            </div>
            <div style="font-size: 16px; line-height: 1.6;">
                {message}
            </div>
        </div>
    </body>
    </html>
    """
    components.html(html, height=220, scrolling=False)


def render_boss_intro():
    html = """
    <html>
    <body style="margin:0; padding:0; font-family:Arial, sans-serif; background:transparent;">
        <div style="
            background: linear-gradient(135deg, #fff4e6, #ffe0cc);
            border: 3px solid #a9441f;
            border-radius: 16px;
            padding: 24px;
            color: #4b2e1f;
            box-shadow: 0 4px 12px rgba(0,0,0,0.12);
        ">
            <div style="
                font-size: 30px;
                font-weight: bold;
                margin-bottom: 12px;
                text-align: center;
            ">
                🚨 Final Boss Encounter
            </div>

            <div style="
                font-size: 18px;
                font-weight: bold;
                text-align: center;
                margin-bottom: 14px;
                color: #7a2f12;
            ">
                Advanced Phishing Threat Detected
            </div>

            <div style="
                font-size: 16px;
                line-height: 1.7;
            ">
                Command has intercepted one final phishing message. This attack is designed to look highly official
                and use urgency, authority, and realistic language all at once.
                <br><br>
                This is your toughest case yet.
                Review every clue carefully, trust your training, and identify the biggest warning sign before the attacker succeeds.
            </div>
        </div>
    </body>
    </html>
    """
    components.html(html, height=290, scrolling=False)


def render_badge_panel(score):
    badge_defs = [
        (0, "📘", "Trainee", "Start your training"),
        (6, "🪪", "Rookie Detective", "Earn 6 correct"),
        (12, "🧩", "Junior Detective", "Earn 12 correct"),
        (18, "🔍", "Senior Detective", "Earn 18 correct"),
        (24, "🕵️", "Master Detective", "Earn 24 correct"),
        (31, "🏆", "Lead Detective", "Beat the boss"),
    ]

    cards = []
    for threshold, icon, name, subtitle in badge_defs:
        unlocked = score >= threshold
        bg = "#fff8e7" if unlocked else "#ece7dc"
        border = "#8b6f47" if unlocked else "#b7aa92"
        color = "#4b3b28" if unlocked else "#8a806f"
        status = "Unlocked" if unlocked else "Locked"

        cards.append(f"""
        <div style="
            border-radius: 12px;
            padding: 12px;
            text-align: center;
            font-size: 14px;
            font-weight: bold;
            background-color: {bg};
            border: 2px solid {border};
            color: {color};
        ">
            <div style="font-size: 28px; margin-bottom: 6px;">{icon}</div>
            <div>{name}</div>
            <div style="font-size: 12px; margin-top: 6px; font-weight: normal;">{subtitle}</div>
            <div style="font-size: 12px; margin-top: 6px; font-weight: normal;">{status}</div>
        </div>
        """)

    html = f"""
    <html>
    <body style="margin:0; padding:0; background:transparent; font-family:Arial, sans-serif;">
        <div style="
            background-color: #fffdf6;
            border: 2px solid #8b6f47;
            border-radius: 14px;
            padding: 16px;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        ">
            <div style="
                font-size: 22px;
                font-weight: bold;
                color: #4b3b28;
                text-align: center;
            ">
                Badge Board
            </div>

            <div style="
                font-size: 15px;
                color: #5f5142;
                text-align: center;
                margin-top: 6px;
            ">
                Unlock new ranks by solving cases correctly.
            </div>

            <div style="
                display: grid;
                grid-template-columns: 1fr;
                gap: 10px;
                margin-top: 12px;
            ">
                {''.join(cards)}
            </div>
        </div>
    </body>
    </html>
    """
    components.html(html, height=720, scrolling=True)


def render_intro():
    intro_html = """
    <html>
    <body style="margin:0; padding:0; font-family:Arial, sans-serif; background:transparent;">
        <div style="
            background-color: #fffdf6;
            border: 2px solid #8b6f47;
            border-radius: 14px;
            padding: 18px;
            color: #4b3b28;
            box-shadow: 0 2px 6px rgba(0,0,0,0.08);
        ">
            <div style="font-size: 24px; font-weight: bold; margin-bottom: 10px;">
                Welcome, New Trainee
            </div>
            <div style="font-size: 16px; line-height: 1.6;">
                Phishing is a type of online scam where someone tries to trick you into clicking a bad link,
                sharing personal information, sending money, or giving away passwords and verification codes.
                These messages often pretend to come from trusted people, schools, companies, or apps.
                <br><br>
                Your mission is to examine each case carefully, look for warning signs, and identify the
                biggest suspicious clue.
                <br><br>
                <strong>Story Mode:</strong> Work through the original case files, story checkpoints, and
                final boss case. Each correct answer adds 1 point to your story score and helps you unlock
                detective promotions and badges as you progress through the investigation.
                <br><br>
                <strong>Time Crunch:</strong> Race through as many cases as you can in 5 minutes for extra
                practice. Correct answers award points based on difficulty
                (Easy: 100, Medium: 250, Hard: 500), and your streak multiplier can boost your score up to 5x.
                <br><br>
                After you complete Story Mode, use Time Crunch to get more practice, improve your speed,
                and climb the leaderboard.
            </div>
        </div>
    </body>
    </html>
    """
    components.html(intro_html, height=430, scrolling=False)


def render_message_html(msg):
    message_type = msg["type"].lower()

    if message_type == "email":
        sender_name = msg.get("sender_name", msg["sender"])
        subject = msg.get("subject", "No Subject")
        time = msg.get("time", "3:14 PM")
        body = msg["message"].replace("\n", "<br>")
        return f"""
        <div style="
            background: #f8f1dc;
            border: 1px solid #a98a62;
            border-radius: 10px;
            padding: 14px;
            min-height: 380px;
        ">
            <div style="
                font-size: 13px;
                font-weight: bold;
                color: #5b4630;
                border-bottom: 1px dashed #a98a62;
                padding-bottom: 8px;
                margin-bottom: 12px;
                letter-spacing: 0.5px;
            ">
                EMAIL EVIDENCE
            </div>

            <div style="
                font-size: 18px;
                font-weight: bold;
                color: #2f2418;
                margin-bottom: 12px;
            ">
                {subject}
            </div>

            <div style="
                font-size: 14px;
                color: #4b3b28;
                line-height: 1.6;
                margin-bottom: 12px;
            ">
                <strong>From:</strong> {sender_name} &lt;{msg['sender']}&gt;<br>
                <strong>Time:</strong> {time}
            </div>

            <div style="
                background: rgba(255,255,255,0.55);
                border-left: 4px solid #8b6f47;
                padding: 12px;
                font-size: 16px;
                line-height: 1.7;
                color: #2f2418;
            ">
                {body}
            </div>
        </div>
        """

    if message_type == "text":
        time = msg.get("time", "4:52 PM")
        body = msg["message"].replace("\n", "<br>")
        return f"""
        <div style="
            background: #f8f1dc;
            border: 1px solid #a98a62;
            border-radius: 10px;
            padding: 14px;
            min-height: 380px;
        ">
            <div style="
                font-size: 13px;
                font-weight: bold;
                color: #5b4630;
                border-bottom: 1px dashed #a98a62;
                padding-bottom: 8px;
                margin-bottom: 12px;
                letter-spacing: 0.5px;
            ">
                TEXT MESSAGE EVIDENCE
            </div>

            <div style="
                background: #111;
                border-radius: 24px;
                padding: 14px;
                max-width: 95%;
                margin: 0 auto;
            ">
                <div style="
                    background: #f7f7f7;
                    border-radius: 18px;
                    padding: 14px;
                ">
                    <div style="
                        text-align: center;
                        font-size: 15px;
                        font-weight: bold;
                        color: #222;
                        margin-bottom: 14px;
                    ">
                        {msg['sender']}
                    </div>

                    <div style="
                        background: #e9e9eb;
                        color: #111;
                        padding: 12px 14px;
                        border-radius: 18px;
                        font-size: 16px;
                        line-height: 1.5;
                    ">
                        {body}
                    </div>

                    <div style="
                        font-size: 11px;
                        color: #777;
                        margin-top: 8px;
                    ">
                        {time}
                    </div>
                </div>
            </div>
        </div>
        """

    if message_type == "dm":
        sender_name = msg.get("sender_name", msg["sender"])
        username = msg.get("username", msg["sender"])
        time = msg.get("time", "5:07 PM")
        body = msg["message"].replace("\n", "<br>")
        return f"""
        <div style="
            background: #f8f1dc;
            border: 1px solid #a98a62;
            border-radius: 10px;
            padding: 14px;
            min-height: 380px;
        ">
            <div style="
                font-size: 13px;
                font-weight: bold;
                color: #5b4630;
                border-bottom: 1px dashed #a98a62;
                padding-bottom: 8px;
                margin-bottom: 12px;
                letter-spacing: 0.5px;
            ">
                DIRECT MESSAGE EVIDENCE
            </div>

            <div style="
                border: 1px solid #dbdbdb;
                border-radius: 14px;
                background: white;
                overflow: hidden;
            ">
                <div style="
                    border-bottom: 1px solid #efefef;
                    padding: 12px 16px;
                    display: flex;
                    align-items: center;
                ">
                    <div style="
                        width: 38px;
                        height: 38px;
                        border-radius: 50%;
                        background: linear-gradient(135deg, #f9ce34, #ee2a7b, #6228d7);
                        margin-right: 10px;
                        flex-shrink: 0;
                    "></div>

                    <div style="flex: 1;">
                        <div style="font-size: 14px; font-weight: 600; color: #111;">
                            {sender_name}
                        </div>
                        <div style="font-size: 12px; color: #777;">
                            @{username}
                        </div>
                    </div>

                    <div style="font-size: 12px; color: #777;">
                        {time}
                    </div>
                </div>

                <div style="padding: 16px;">
                    <div style="
                        background: #f1f3f4;
                        border-radius: 16px;
                        padding: 12px 14px;
                        font-size: 15px;
                        line-height: 1.5;
                        color: #222;
                        display: inline-block;
                        max-width: 90%;
                    ">
                        {body}
                    </div>
                </div>
            </div>
        </div>
        """

    return f"""
    <div style="
        background: #f8f1dc;
        border: 1px solid #a98a62;
        border-radius: 10px;
        padding: 14px;
        min-height: 320px;
        font-size: 16px;
        color: #2f2418;
    ">
        {msg["message"]}
    </div>
    """


def render_full_case_folder(case_number, difficulty, msg, question_text, is_boss=False):
    folder_title = "FINAL BOSS DOSSIER" if is_boss else f"CASE FILE #{case_number}"
    priority = "CRITICAL" if is_boss else difficulty.upper()
    message_html = render_message_html(msg)

    html = f"""
    <html>
    <body style="margin:0; padding:0; background:transparent; font-family:Arial, sans-serif;">
        <div style="
            position: relative;
            margin-top: 12px;
            background: #d8b98b;
            border: 2px solid #8b6f47;
            border-radius: 10px;
            padding: 16px;
            box-shadow: 0 6px 16px rgba(0,0,0,0.18);
        ">

            <div style="
                position: absolute;
                top: -18px;
                left: 16px;
                background: #caa36a;
                border: 2px solid #8b6f47;
                border-bottom: none;
                border-radius: 8px 8px 0 0;
                padding: 8px 16px;
                font-weight: bold;
                color: #3b2f22;
                font-size: 15px;
                letter-spacing: 0.5px;
            ">
                {folder_title}
            </div>

            <div style="
                display: flex;
                justify-content: space-between;
                align-items: center;
                background: #efe2c3;
                border: 1px solid #a98a62;
                border-radius: 8px;
                padding: 10px 14px;
                margin-top: 10px;
                margin-bottom: 12px;
                color: #4b3b28;
                font-size: 14px;
                font-weight: bold;
            ">
                <div>PHISHING DETECTION ANALYSIS REPORT</div>
                <div>PRIORITY: {priority}</div>
            </div>

            <div style="
                display: grid;
                grid-template-columns: 1fr 1fr;
                gap: 14px;
                align-items: start;
            ">

                <div style="
                    background: #ead8b4;
                    border: 2px solid #a98a62;
                    border-radius: 14px;
                    padding: 14px;
                    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.35);
                ">
                    <div style="
                        font-size: 20px;
                        font-weight: bold;
                        color: #3b2f22;
                        margin-bottom: 8px;
                    ">
                        Evidence Folder
                    </div>
                    {message_html}
                </div>

                <div style="
                    background: #ead8b4;
                    border: 2px solid #a98a62;
                    border-radius: 14px;
                    padding: 14px;
                    box-shadow: inset 0 0 0 1px rgba(255,255,255,0.35);
                    min-height: 360px;
                ">
                    <div style="
                        font-size: 24px;
                        font-weight: bold;
                        color: #2f2418;
                        margin-bottom: 8px;
                    ">
                        Officer's Task
                    </div>

                    <div style="
                        font-size: 15px;
                        color: #4b3b28;
                        line-height: 1.55;
                        margin-bottom: 10px;
                    ">
                        Review the provided evidence and determine which part of the message is the strongest phishing clue.
                    </div>

                    <div style="
                        background: rgba(255,255,255,0.55);
                        border-left: 5px solid #8b6f47;
                        padding: 14px;
                        font-size: 17px;
                        line-height: 1.55;
                        color: #2f2418;
                        margin-bottom: 8px;
                    ">
                        {question_text}
                    </div>

                    <div style="
                        font-size: 14px;
                        font-weight: bold;
                        color: #6a583f;
                        margin-top: 4px;
                    ">
                        Select your official finding below.
                    </div>

                    <div style="
                        margin-top: 12px;
                        font-size: 13px;
                        color: #6a583f;
                        border-top: 1px dashed #a98a62;
                        padding-top: 8px;
                    ">
                        WARNING: Only one choice can be marked correct.
                    </div>
                </div>
            </div>
        </div>
    </body>
    </html>
    """
    components.html(html, height=610, scrolling=False)


def render_answers_panel():
    st.markdown(
        """
        <div class="answers-shell">
            <div class="answers-paper">
                <div class="answers-title">Official Findings Form</div>
                <div class="answers-subtitle">
                    Mark one conclusion below. Multiple selections are not allowed on this report.
                </div>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def render_checkbox_choices(options, key_prefix, disabled=False):
    if f"{key_prefix}_selected" not in st.session_state:
        st.session_state[f"{key_prefix}_selected"] = None

    selected = st.session_state[f"{key_prefix}_selected"]
    current_values = {}

    for i, option in enumerate(options):
        checkbox_key = f"{key_prefix}_option_{i}"
        checked = st.checkbox(
            option,
            value=(selected == option),
            key=checkbox_key,
            disabled=disabled,
        )
        current_values[option] = checked

    checked_options = [opt for opt, checked in current_values.items() if checked]

    if len(checked_options) == 1:
        st.session_state[f"{key_prefix}_selected"] = checked_options[0]
        return checked_options[0]

    if len(checked_options) > 1:
        latest = checked_options[-1]
        for i, option in enumerate(options):
            st.session_state[f"{key_prefix}_option_{i}"] = (option == latest)
        st.session_state[f"{key_prefix}_selected"] = latest
        st.rerun()

    st.session_state[f"{key_prefix}_selected"] = None
    return None


def render_ending(final_score, total_cases, final_badge):
    html = f"""
    <html>
    <body style="margin:0; padding:0; font-family:Arial, sans-serif; background:transparent;">
        <div style="
            background-color: #fffdf6;
            border: 2px solid #8b6f47;
            border-radius: 16px;
            padding: 22px;
            color: #4b3b28;
            box-shadow: 0 2px 8px rgba(0,0,0,0.08);
        ">
            <div style="font-size: 26px; font-weight: bold; margin-bottom: 12px;">
                Congratulations, Detective!
            </div>
            <div style="font-size: 16px; line-height: 1.7;">
                You completed your investigation and worked through all {total_cases} regular case files plus the final boss encounter.
                Every phishing clue you spotted helped strengthen your cyber safety skills.
                <br><br>
                Phishing attacks can appear in emails, texts, direct messages, and fake websites,
                so continuing to learn how to spot suspicious links, strange sender addresses,
                urgent language, and requests for personal information is an important skill.
                <br><br>
                Great work on earning <strong>{final_score}</strong> points and reaching
                <strong>{final_badge}</strong>. Try the investigation again and see if you can
                improve your score, unlock more badges, and finish the mission even stronger.
            </div>
        </div>
    </body>
    </html>
    """
    components.html(html, height=340, scrolling=False)

# ---------- SCORING HELPERS ----------
def get_base_points(difficulty):
    difficulty = difficulty.lower()

    if difficulty == "easy":
        return 100
    elif difficulty == "medium":
        return 250
    elif difficulty == "hard":
        return 500
    elif difficulty == "boss":
        return 750
    else:
        return 100


def get_streak_multiplier(streak):
    return min(streak + 1, 5)

# ---------- REVIEW HELPERS ----------
def render_review_summary(case_results, block_end, streak):
    block_start = max(1, block_end - 4)

    block_cases = [
        case for case in case_results
        if block_start <= case["case_number"] <= block_end
    ]

    correct_count = sum(1 for case in block_cases if case["is_correct"])
    total_count = len(block_cases)
    points_earned = sum(case.get("points_earned", 0) for case in block_cases)

    type_counts = Counter(case["type"] for case in block_cases)
    difficulty_counts = Counter(case.get("difficulty", "unknown") for case in block_cases)
    missed_cases = [case for case in block_cases if not case["is_correct"]]

    def fmt_counter(counter_obj):
        if not counter_obj:
            return "None"
        return ", ".join(f"{count} {name}" for name, count in counter_obj.items())

    st.markdown(f"## Review Report: Cases {block_start}–{block_end}")
    st.info(
        f"Correct: {correct_count}/{total_count}\n\n"
        f"Points earned: {points_earned}\n\n"
        f"Current streak: {streak}"
    )

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("### Message Types")
        st.write(fmt_counter(type_counts))

    with col2:
        st.markdown("### Difficulty Breakdown")
        st.write(fmt_counter(difficulty_counts))

    if missed_cases:
        st.markdown("### Cases to Review")
        for case in missed_cases:
            with st.expander(f"{case['label']}"):
                st.write(f"**Message Type:** {case['type'].title()}")
                st.write(f"**Difficulty:** {case.get('difficulty', 'Unknown').title()}")
                st.write(f"**Your Answer:** {case['user_choice']}")
                st.write(f"**Correct Answer:** {case['correct_option']}")
                st.write(f"**Explanation:** {case['explanation']}")
    else:
        st.success("Excellent work — you cleared this 5-case block with no misses.")


LEADERBOARD_PATH = Path(__file__).with_name("leaderboard.json")
LEADERBOARD_LIMIT = 10


def load_leaderboards():
    default_board = {"story": [], "time_crunch": []}

    if not LEADERBOARD_PATH.exists():
        return default_board

    try:
        with LEADERBOARD_PATH.open("r", encoding="utf-8") as file:
            data = json.load(file)
    except (json.JSONDecodeError, OSError):
        return default_board

    if not isinstance(data, dict):
        return default_board

    return {
        "story": data.get("story", []) if isinstance(data.get("story", []), list) else [],
        "time_crunch": data.get("time_crunch", []) if isinstance(data.get("time_crunch", []), list) else [],
    }


def save_leaderboards(boards):
    with LEADERBOARD_PATH.open("w", encoding="utf-8") as file:
        json.dump(boards, file, indent=2)


def update_leaderboard(mode, entry):
    boards = load_leaderboards()
    boards.setdefault(mode, [])
    boards[mode].append(entry)
    boards[mode] = sorted(
        boards[mode],
        key=lambda item: (
            item.get("score_points", 0),
            item.get("correct_answers", 0),
            item.get("best_streak", 0),
        ),
        reverse=True,
    )[:LEADERBOARD_LIMIT]
    save_leaderboards(boards)
    return boards[mode]


def render_leaderboard(mode, title, limit=5):
    labels = {"story": "Story Mode", "time_crunch": "Time Crunch"}
    entries = load_leaderboards().get(mode, [])[:limit]

    st.markdown(f"### {title}")

    if not entries:
        st.caption(f"No {labels.get(mode, mode)} scores recorded yet.")
        return

    for rank, entry in enumerate(entries, start=1):
        player_name = entry.get("player_name", "Detective")

        if mode == "story":
            detail = f"{entry.get('score', 0)}/{entry.get('total_cases', 0)} cases"
            extra = f"{entry.get('badge', '📘 Trainee')} • {entry.get('played_at', 'Unknown run')}"
        else:
            detail = f"{entry.get('correct_answers', 0)} correct, {entry.get('cases_attempted', 0)} attempts"
            extra = f"Player: {player_name} • Best streak: {entry.get('best_streak', 0)}"

        st.markdown(
            f"""
            <div style="
                background:#fffaf0;
                border:1px solid #b79b72;
                border-radius:10px;
                padding:10px 12px;
                margin-bottom:8px;
                color:#3b2f22;
            ">
                <div style="font-weight:700;">#{rank} • {player_name} • {entry.get('score_points', 0)} points</div>
                <div style="font-size:14px; margin-top:4px;">{detail}</div>
                <div style="font-size:13px; color:#5a4a3a; margin-top:4px;">{extra}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


@st.dialog("⏰ Time Crunch Complete", width="large", dismissible=False)
def render_time_crunch_results_dialog():
    st.error("Time's up!")
    st.success(f"Final Score: {st.session_state.score_points} points")
    st.write(f"**Correct Cases:** {st.session_state.correct_answers}")
    st.write(f"**Cases Attempted:** {st.session_state.time_crunch_attempted}")
    st.write(f"**Best Streak:** {st.session_state.time_crunch_best_streak}")

    render_leaderboard("time_crunch", "Time Crunch Leaderboard", limit=10)

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Play Time Crunch Again", use_container_width=True):
            start_time_crunch_mode()
            st.rerun()

    with col2:
        if st.button("Return to Story Mode", use_container_width=True):
            reset_story_mode()
            st.rerun()

def format_time_remaining(seconds_left):
    minutes = seconds_left // 60
    seconds = seconds_left % 60
    return f"{minutes}:{seconds:02d}"


def get_time_crunch_remaining_seconds():
    if not st.session_state.time_crunch_active or st.session_state.time_crunch_start is None:
        return None

    elapsed_time = int(time.time() - st.session_state.time_crunch_start)
    return max(0, st.session_state.time_crunch_duration - elapsed_time)


def finalize_time_crunch_run():
    st.session_state.time_crunch_active = False

    if not st.session_state.time_crunch_leaderboard_recorded:
        update_leaderboard(
            "time_crunch",
            {
                "player_name": st.session_state.player_name.strip(),
                "score_points": st.session_state.score_points,
                "correct_answers": st.session_state.correct_answers,
                "cases_attempted": st.session_state.time_crunch_attempted,
                "best_streak": st.session_state.time_crunch_best_streak,
                "played_at": datetime.now().strftime("%Y-%m-%d %I:%M %p"),
            },
        )
        st.session_state.time_crunch_leaderboard_recorded = True

    st.session_state.time_crunch_results_open = True


@st.fragment(run_every=1)
def render_live_time_crunch_timer(location="sidebar"):
    if st.session_state.game_mode != "time_crunch" or not st.session_state.time_crunch_active:
        return

    remaining_time = get_time_crunch_remaining_seconds()
    if remaining_time is None:
        return

    if remaining_time <= 0:
        finalize_time_crunch_run()
        st.rerun()

    if location == "sidebar":
        st.markdown("### ⏱ Time Crunch")
        st.write(f"**Time Left:** {format_time_remaining(remaining_time)}")
        st.write(f"**Cases Attempted:** {st.session_state.time_crunch_attempted}")
        st.write(f"**Best Streak:** {st.session_state.time_crunch_best_streak}")
    else:
        st.caption(f"Time Remaining: {format_time_remaining(remaining_time)}")

DEFAULT_SESSION_STATE = {
    "current_question": 0,
    "score": 0,
    "answered": False,
    "show_explanation": False,
    "user_choice": None,
    "badge_level": 0,
    "badge_name": "📘 Trainee",
    "promotion_message": "",
    "game_started": False,
    "case_results": [],
    "celebrate_promotion": False,
    "show_story": True,
    "show_boss_intro": True,
    "celebrate_boss_win": False,
    "score_points": 0,
    "correct_answers": 0,
    "streak": 0,
    "last_points_earned": 0,
    "show_review": False,
    "review_block_end": 0,
    "game_mode": "story",
    "time_crunch_active": False,
    "time_crunch_start": None,
    "time_crunch_duration": 300,
    "time_crunch_pool": [],
    "time_crunch_index": 0,
    "time_crunch_attempted": 0,
    "time_crunch_best_streak": 0,
    "story_leaderboard_recorded": False,
    "time_crunch_leaderboard_recorded": False,
    "player_name": "",
    "time_crunch_results_open": False,
}


def initialize_session_state():
    for key, value in DEFAULT_SESSION_STATE.items():
        if key not in st.session_state:
            st.session_state[key] = value.copy() if isinstance(value, list) else value


def reset_story_mode(start_immediately=False):
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.show_explanation = False
    st.session_state.user_choice = None
    st.session_state.badge_level = 0
    st.session_state.badge_name = "📘 Trainee"
    st.session_state.promotion_message = ""
    st.session_state.game_started = start_immediately
    st.session_state.case_results = []
    st.session_state.celebrate_promotion = False
    st.session_state.show_story = True
    st.session_state.show_boss_intro = True
    st.session_state.celebrate_boss_win = False
    st.session_state.score_points = 0
    st.session_state.correct_answers = 0
    st.session_state.streak = 0
    st.session_state.last_points_earned = 0
    st.session_state.show_review = False
    st.session_state.review_block_end = 0
    st.session_state.game_mode = "story"
    st.session_state.time_crunch_active = False
    st.session_state.time_crunch_start = None
    st.session_state.time_crunch_pool = []
    st.session_state.time_crunch_index = 0
    st.session_state.time_crunch_attempted = 0
    st.session_state.time_crunch_best_streak = 0
    st.session_state.story_leaderboard_recorded = False
    st.session_state.time_crunch_leaderboard_recorded = False
    st.session_state.time_crunch_results_open = False


def start_time_crunch_mode():
    st.session_state.current_question = 0
    st.session_state.score = 0
    st.session_state.answered = False
    st.session_state.show_explanation = False
    st.session_state.user_choice = None
    st.session_state.badge_level = 0
    st.session_state.badge_name = "📘 Trainee"
    st.session_state.promotion_message = ""
    st.session_state.game_started = True
    st.session_state.case_results = []
    st.session_state.celebrate_promotion = False
    st.session_state.show_story = False
    st.session_state.show_boss_intro = False
    st.session_state.celebrate_boss_win = False
    st.session_state.score_points = 0
    st.session_state.correct_answers = 0
    st.session_state.streak = 0
    st.session_state.last_points_earned = 0
    st.session_state.show_review = False
    st.session_state.review_block_end = 0
    st.session_state.game_mode = "time_crunch"
    st.session_state.time_crunch_active = True
    st.session_state.time_crunch_start = time.time()
    st.session_state.time_crunch_pool = random.sample(TIME_CRUNCH_CASES, len(TIME_CRUNCH_CASES))
    st.session_state.time_crunch_index = 0
    st.session_state.time_crunch_attempted = 0
    st.session_state.time_crunch_best_streak = 0
    st.session_state.story_leaderboard_recorded = False
    st.session_state.time_crunch_leaderboard_recorded = False
    st.session_state.time_crunch_results_open = False


# ---------- SESSION STATE ----------
initialize_session_state()
    
# ---------- HEADER ----------
st.markdown('<div class="game-title">🕵️ The Phishing Files</div>', unsafe_allow_html=True)
st.markdown(
    """
    <div class="game-subtitle">
        Welcome, Detective. Review each case file and identify the biggest suspicious clue.
    </div>
    """,
    unsafe_allow_html=True,
)

# ---------- INTRO / START SCREEN ----------
if not st.session_state.game_started:
    render_intro()
    st.write("")

    st.text_input(
        "Detective Name",
        key="player_name",
        placeholder="Enter your name for the leaderboard",
    )

    st.markdown("## Choose Your Mode")

    col1, col2 = st.columns(2)

    with col1:
        if st.button("Start Story Mode", use_container_width=True):
            if st.session_state.player_name.strip():
                reset_story_mode(start_immediately=True)
                st.rerun()
            else:
                st.warning("Enter your detective name before starting.")

    with col2:
        if st.button("Start Time Crunch", use_container_width=True):
            if st.session_state.player_name.strip():
                start_time_crunch_mode()
                st.rerun()
            else:
                st.warning("Enter your detective name before starting.")

    st.stop()

total_regular_cases = len(STORY_MODE_CASES)
total_playable_cases = total_regular_cases + 1

# ---------- TIME CRUNCH END SCREEN ----------
if st.session_state.game_mode == "time_crunch" and st.session_state.time_crunch_active:
    remaining_time = get_time_crunch_remaining_seconds()

    if remaining_time is not None and remaining_time <= 0:
        finalize_time_crunch_run()
        st.rerun()

if (
    st.session_state.game_mode == "time_crunch"
    and not st.session_state.time_crunch_active
    and st.session_state.time_crunch_results_open
):
    render_time_crunch_results_dialog()
    st.stop()

if st.session_state.game_mode == "time_crunch":
    remaining_time = get_time_crunch_remaining_seconds()
    if remaining_time is not None and remaining_time <= 0:
        finalize_time_crunch_run()
        st.rerun()

# ---------- END OF GAME ----------
if st.session_state.current_question > total_regular_cases:
    final_score = st.session_state.score
    _, final_badge = get_badge(final_score)

    if not st.session_state.story_leaderboard_recorded:
        update_leaderboard(
            "story",
            {
                "player_name": st.session_state.player_name.strip(),
                "score_points": st.session_state.score_points,
                "score": final_score,
                "total_cases": total_playable_cases,
                "correct_answers": st.session_state.correct_answers,
                "best_streak": st.session_state.streak,
                "badge": final_badge,
                "played_at": datetime.now().strftime("%Y-%m-%d %I:%M %p"),
            },
        )
        st.session_state.story_leaderboard_recorded = True

    if st.session_state.celebrate_boss_win:
        st.snow()
        st.session_state.celebrate_boss_win = False

    st.success(f"Investigation Complete! Final Score: {final_score}/{total_playable_cases}")
    st.markdown(
        f"<div class='rank-box'>Final Badge: {final_badge}</div>",
        unsafe_allow_html=True
    )
    render_ending(final_score, total_regular_cases, final_badge)
    render_leaderboard("story", "Story Mode Leaderboard", limit=10)

    st.markdown("## Case Report")
    missed_cases = [case for case in st.session_state.case_results if not case["is_correct"]]

    if not missed_cases:
        st.success("Excellent work — you solved every case correctly, including the boss case.")
    else:
        st.write("Here are the cases you missed and the clues to review:")
        for case in missed_cases:
            with st.expander(f"{case['label']} — Review"):
                st.write(f"**Message Type:** {case['type'].title()}")
                st.write(f"**Your Answer:** {case['user_choice']}")
                st.write(f"**Correct Answer:** {case['correct_option']}")
                st.write(f"**Explanation:** {case['explanation']}")

    if st.button("Play Again", use_container_width=True):
        reset_story_mode()
        st.rerun()
    st.stop()

# ---------- STORY SCREEN ----------
current_index = st.session_state.current_question
if st.session_state.show_story and current_index in story_events:
    render_story_event(current_index, st.session_state.score, max(current_index, 1))

    if st.button("Continue Investigation", use_container_width=True):
        st.session_state.show_story = False
        st.rerun()
    st.stop()

# ---------- REVIEW SCREEN ----------
if st.session_state.show_review:
    render_review_summary(
        case_results=st.session_state.case_results,
        block_end=st.session_state.review_block_end,
        streak=st.session_state.streak
    )

    if st.button("Continue Investigation", use_container_width=True):
        st.session_state.show_review = False
        st.session_state.show_story = True
        st.rerun()

    st.stop()

# ---------- BOSS INTRO SCREEN ----------
if current_index == total_regular_cases and st.session_state.show_boss_intro:
    st.error("🚨 BOSS THREAT DETECTED")
    st.warning("The attackers have launched their most convincing phishing message yet.")
    render_boss_intro()

    if st.button("Begin Final Encounter", use_container_width=True):
        st.session_state.show_boss_intro = False
        st.rerun()
    st.stop()

# ---------- CHOOSE CURRENT CASE ----------
if st.session_state.game_mode == "time_crunch":
    is_boss_case = False

    if st.session_state.time_crunch_index >= len(st.session_state.time_crunch_pool):
        st.session_state.time_crunch_pool = random.sample(TIME_CRUNCH_CASES, len(TIME_CRUNCH_CASES))
        st.session_state.time_crunch_index = 0

    current_msg = st.session_state.time_crunch_pool[st.session_state.time_crunch_index]
else:
    is_boss_case = current_index == total_regular_cases
    current_msg = boss_case if is_boss_case else STORY_MODE_CASES[current_index]

# ---------- MAIN LAYOUT ----------
main_col, side_col = st.columns([3, 1])

with side_col:
    st.subheader("🕵️ Detective Status")

    current_multiplier = get_streak_multiplier(st.session_state.streak)

    st.write(f"**Points:** {st.session_state.score_points}")
    st.write(f"**Correct Cases:** {st.session_state.correct_answers}")
    st.write(f"**Streak:** {st.session_state.streak}")
    st.write(f"**Multiplier:** {current_multiplier}x")

    if st.session_state.game_mode == "story":
        _, current_badge = get_badge(st.session_state.score)
        next_threshold, next_badge_name, remaining = get_next_badge_info(st.session_state.score)

        st.write(f"**Current Badge:** {current_badge}")
        render_badge_panel(st.session_state.score)
        
        if next_threshold is not None:
            progress_to_next = st.session_state.score / next_threshold
            st.write(f"**Next Badge:** {next_badge_name}")
            st.progress(progress_to_next)
            st.caption(f"{remaining} more correct answer(s) to unlock it.")
        else:
            st.success("All badge levels unlocked.")

    if st.session_state.game_mode == "time_crunch" and st.session_state.time_crunch_active:
        render_live_time_crunch_timer("sidebar")

    if st.session_state.last_points_earned > 0:
        st.success(f"Last Score: +{st.session_state.last_points_earned}")

    if st.button("Restart Investigation", use_container_width=True):
        reset_story_mode()
        st.rerun()

    leaderboard_mode = "story" if st.session_state.game_mode == "story" else "time_crunch"
    leaderboard_title = "Story Mode Leaderboard" if leaderboard_mode == "story" else "Time Crunch Leaderboard"
    render_leaderboard(leaderboard_mode, leaderboard_title)

with main_col:
    completed_cases = st.session_state.current_question
    time_crunch_locked = (
        st.session_state.game_mode == "time_crunch"
        and not st.session_state.time_crunch_active
    )

    if st.session_state.game_mode == "time_crunch" and st.session_state.time_crunch_active:
        render_live_time_crunch_timer("main")

    if st.session_state.game_mode == "story":
        progress_value = completed_cases / total_playable_cases
        st.markdown("### Investigation Progress")
        st.progress(progress_value)
        st.write(f"Completed Cases: {completed_cases} / {total_playable_cases}")

    render_full_case_folder(
        case_number=st.session_state.current_question + 1,
        difficulty=current_msg["difficulty"].title(),
        msg=current_msg,
        question_text=current_msg["question"],
        is_boss=is_boss_case
    )

    render_answers_panel()

    key_prefix = (
        f"case_{st.session_state.current_question}"
        if st.session_state.game_mode == "story"
        else f"timecrunch_{st.session_state.time_crunch_index}"
    )

    selected_option = render_checkbox_choices(
        options=current_msg["options"],
        key_prefix=key_prefix,
        disabled=st.session_state.answered or time_crunch_locked,
    )

    if not st.session_state.answered and not time_crunch_locked:
        if st.button("Submit Answer", use_container_width=True):
            if selected_option is None:
                st.warning("Please choose an answer before submitting.")
            else:
                st.session_state.answered = True
                st.session_state.show_explanation = True
                st.session_state.user_choice = selected_option

                is_correct = selected_option == current_msg["correct_option"]

                if st.session_state.game_mode == "time_crunch":
                    st.session_state.time_crunch_attempted += 1

                if is_correct:
                    base_points = get_base_points(current_msg["difficulty"])
                    multiplier = get_streak_multiplier(st.session_state.streak)
                    earned_points = base_points * multiplier

                    st.session_state.score_points += earned_points
                    st.session_state.correct_answers += 1
                    st.session_state.score += 1
                    st.session_state.streak += 1
                    st.session_state.last_points_earned = earned_points

                    if st.session_state.game_mode == "time_crunch":
                        st.session_state.time_crunch_best_streak = max(
                            st.session_state.time_crunch_best_streak,
                            st.session_state.streak
                        )

                    if st.session_state.game_mode == "story":
                        new_badge_level, new_badge_name = get_badge(st.session_state.correct_answers)

                        if new_badge_level > st.session_state.badge_level:
                            st.session_state.badge_level = new_badge_level
                            st.session_state.badge_name = new_badge_name
                            st.session_state.promotion_message = (
                                f"🎉 Promotion earned! You are now a {new_badge_name}!"
                            )
                            st.session_state.celebrate_promotion = True

                    if is_boss_case:
                        st.session_state.celebrate_boss_win = True
                else:
                    st.session_state.streak = 0
                    st.session_state.last_points_earned = 0

                label = "Boss Case" if is_boss_case else f"Case #{st.session_state.current_question + 1}"

                points_earned = st.session_state.last_points_earned if is_correct else 0

                st.session_state.case_results.append(
                    {
                        "case_number": st.session_state.current_question + 1,
                        "label": label,
                        "type": current_msg["type"],
                        "difficulty": current_msg["difficulty"],
                        "user_choice": selected_option,
                        "correct_option": current_msg["correct_option"],
                        "explanation": current_msg["explanation"],
                        "is_correct": is_correct,
                        "points_earned": points_earned,
                    }
                )

    if st.session_state.show_explanation:
        if st.session_state.user_choice == current_msg["correct_option"]:
            if is_boss_case:
                st.success(f"🏆 Boss defeated! You earned {st.session_state.last_points_earned} points.")
            else:
                st.success(f"🕵️ Case Solved! You earned {st.session_state.last_points_earned} points.")
        else:
            if is_boss_case:
                st.error("🚨 The boss case was missed. Your streak has been reset.")
            else:
                st.error("🔍 Missed Clue! Your streak has been reset.")

        if st.session_state.game_mode == "story" and st.session_state.promotion_message:
            st.success(st.session_state.promotion_message)

        if st.session_state.game_mode == "story" and st.session_state.celebrate_promotion:
            st.balloons()
            st.session_state.celebrate_promotion = False

        if is_boss_case and st.session_state.user_choice == current_msg["correct_option"]:
            st.snow()

        st.info(f"**Correct Answer:** {current_msg['correct_option']}")
        st.write(f"**Evidence Review:** {current_msg['explanation']}")

        next_label = "Finish Mission" if is_boss_case else "Next Case"

        if st.button(next_label, use_container_width=True):
            case_key_prefix = f"case_{st.session_state.current_question if st.session_state.game_mode == 'story' else 'timecrunch'}"
            selected_key = f"{case_key_prefix}_selected"

            if selected_key in st.session_state:
                del st.session_state[selected_key]

            for i in range(len(current_msg["options"])):
                option_key = f"{case_key_prefix}_option_{i}"
                if option_key in st.session_state:
                    del st.session_state[option_key]

            if st.session_state.game_mode == "time_crunch":
                st.session_state.time_crunch_index += 1
                st.session_state.answered = False
                st.session_state.show_explanation = False
                st.session_state.user_choice = None
                st.session_state.promotion_message = ""
                st.rerun()
            else:
                just_finished_case = st.session_state.current_question + 1

                st.session_state.current_question += 1
                st.session_state.answered = False
                st.session_state.show_explanation = False
                st.session_state.user_choice = None
                st.session_state.promotion_message = ""
                st.session_state.show_story = True
                st.rerun()

    st.markdown(
        f"<div class='score-box'>Evidence Board Score: {st.session_state.score_points} points</div>",
        unsafe_allow_html=True,
    )
