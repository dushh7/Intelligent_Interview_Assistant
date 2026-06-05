"""
resource_fetcher.py

Purpose:
---------
Provide learning resources for recommended topics.

Features:
---------
1. Course recommendations
2. Documentation links
3. Learning references
4. Interview preparation resources

Used In:
---------
Module 10 - Learning Recommendations
"""

from src.utils.logger import get_logger

logger = get_logger(__name__)


class ResourceFetcher:

    def __init__(self):
        logger.info(
            "ResourceFetcher Initialized"
        )

    def fetch_resources(
        self,
        skill
    ):
        """
        Return learning resources
        for a given skill.
        """

        resources = {

            "python": [
                "https://docs.python.org/3/",
                "https://realpython.com/",
                "https://www.w3schools.com/python/"
            ],

            "sql": [
                "https://www.w3schools.com/sql/",
                "https://sqlbolt.com/",
                "https://mode.com/sql-tutorial/"
            ],

            "machine learning": [
                "https://scikit-learn.org/",
                "https://developers.google.com/machine-learning",
                "https://www.coursera.org/learn/machine-learning"
            ],

            "deep learning": [
                "https://pytorch.org/tutorials/",
                "https://www.tensorflow.org/tutorials",
                "https://www.deeplearning.ai/"
            ],

            "nlp": [
                "https://huggingface.co/learn",
                "https://www.nltk.org/",
                "https://spacy.io/"
            ],

            "rag": [
                "https://python.langchain.com/",
                "https://www.trychroma.com/",
                "https://www.pinecone.io/learn/"
            ],

            "streamlit": [
                "https://docs.streamlit.io/",
                "https://streamlit.io/gallery",
                "https://blog.streamlit.io/"
            ]
        }

        try:

            result = resources.get(
                skill.lower(),
                ["No resources found."]
            )

            logger.info(
                f"Resources fetched for {skill}"
            )

            return result

        except Exception as e:

            logger.error(
                f"Resource fetching failed: {e}"
            )

            return []