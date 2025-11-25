"""Small example app demonstrating models and logging.
"""
import logging
from utils.logging_utils import setup_logging
from models import sample_user

def main():
    setup_logging()
    logger = logging.getLogger(__name__)

    user = sample_user()
    logger.info("Created sample user: %s", user)

    # Print a simple representation
    print("User (dict):", user.to_dict())

if __name__ == "__main__":
    main()
