"""
session_manager.py

Purpose:
---------
Manage user interview sessions.

Features:
---------
1. Create session
2. Get session
3. Update session
4. Delete session
5. Track interview progress

Used In:
---------
- Mock Interview Module
- Conversation Memory
- Streamlit Dashboard
"""

import uuid
from datetime import datetime

from src.utils.logger import get_logger

logger = get_logger(__name__)


class SessionManager:

    def __init__(self):

        self.sessions = {}

        logger.info(
            "Session Manager Initialized"
        )

    def create_session(self):
        """
        Create a new interview session.
        """

        try:

            session_id = str(uuid.uuid4())

            self.sessions[session_id] = {
                "created_at": datetime.now().strftime(
                    "%Y-%m-%d %H:%M:%S"
                ),
                "questions": [],
                "answers": [],
                "score": 0
            }

            logger.info(
                f"Session Created: {session_id}"
            )

            return session_id

        except Exception as e:

            logger.error(
                f"Session creation failed: {e}"
            )

            return None

    def get_session(self, session_id):
        """
        Retrieve session data.
        """

        return self.sessions.get(session_id)

    def add_question(
        self,
        session_id,
        question
    ):
        """
        Add question to session.
        """

        try:

            if session_id in self.sessions:

                self.sessions[session_id][
                    "questions"
                ].append(question)

                logger.info(
                    "Question added to session"
                )

        except Exception as e:

            logger.error(
                f"Question add failed: {e}"
            )

    def add_answer(
        self,
        session_id,
        answer
    ):
        """
        Add answer to session.
        """

        try:

            if session_id in self.sessions:

                self.sessions[session_id][
                    "answers"
                ].append(answer)

                logger.info(
                    "Answer added to session"
                )

        except Exception as e:

            logger.error(
                f"Answer add failed: {e}"
            )

    def update_score(
        self,
        session_id,
        score
    ):
        """
        Update session score.
        """

        try:

            if session_id in self.sessions:

                self.sessions[session_id][
                    "score"
                ] = score

                logger.info(
                    f"Score Updated: {score}"
                )

        except Exception as e:

            logger.error(
                f"Score update failed: {e}"
            )

    def delete_session(
        self,
        session_id
    ):
        """
        Delete session.
        """

        try:

            if session_id in self.sessions:

                del self.sessions[session_id]

                logger.info(
                    f"Session Deleted: {session_id}"
                )

        except Exception as e:

            logger.error(
                f"Session delete failed: {e}"
            )

    def get_all_sessions(self):
        """
        Return all sessions.
        """

        return self.sessions


if __name__ == "__main__":

    manager = SessionManager()

    session_id = manager.create_session()

    manager.add_question(
        session_id,
        "What is Python?"
    )

    manager.add_answer(
        session_id,
        "Python is a programming language."
    )

    manager.update_score(
        session_id,
        85
    )

    print(
        manager.get_session(session_id)
    )