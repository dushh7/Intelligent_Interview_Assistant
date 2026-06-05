"""
conversation_memory.py

Purpose:
---------
Store and manage interview conversation history.

Features:
---------
1. Save interview conversations
2. Retrieve chat history
3. Clear memory
4. Display conversation logs

Used In:
---------
Module 13 - Conversation Memory
"""

from datetime import datetime

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ConversationMemory:

    def __init__(self):

        self.memory = []

        logger.info(
            "Conversation Memory Initialized"
        )

    def add_message(
        self,
        role: str,
        message: str
    ):
        """
        Add message to memory.
        """

        try:

            self.memory.append(
                {
                    "timestamp": datetime.now().strftime(
                        "%Y-%m-%d %H:%M:%S"
                    ),
                    "role": role,
                    "message": message
                }
            )

            logger.info(
                f"Message stored: {role}"
            )

        except Exception as e:

            logger.error(
                f"Failed to store message: {e}"
            )

    def get_history(self):
        """
        Return complete conversation history.
        """

        return self.memory

    def get_last_messages(
        self,
        count=5
    ):
        """
        Return recent messages.
        """

        return self.memory[-count:]

    def clear_memory(self):
        """
        Clear all conversation history.
        """

        self.memory = []

        logger.info(
            "Conversation memory cleared"
        )

    def display_history(self):
        """
        Print conversation history.
        """

        for chat in self.memory:

            print(
                f"[{chat['timestamp']}] "
                f"{chat['role']}: "
                f"{chat['message']}"
            )


if __name__ == "__main__":

    memory = ConversationMemory()

    memory.add_message(
        "User",
        "Tell me about Python."
    )

    memory.add_message(
        "Assistant",
        "Python is a programming language."
    )

    print("\nConversation History:\n")

    memory.display_history()