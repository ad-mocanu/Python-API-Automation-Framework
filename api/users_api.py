import logging
import requests

from config import logging_config
from config.config import BASE_URL, USERS_ENDPOINT

logger = logging.getLogger(__name__)

class UsersAPI:

    def __init__(self):
        self.base_url = BASE_URL
        self.endpoint = USERS_ENDPOINT
        
    def get_users(self):
     
            url = self.base_url + self.endpoint
            logger.info(f"Sending GET request to: {url}")
            try:
                response = requests.get(url, timeout=10)
                logger.info(f"Status code: {response.status_code}")
                logger.info(
                    f"Response time: {response.elapsed.total_seconds()} seconds"
                )
                return response

            except requests.exceptions.Timeout:
                logger.error(f"Request timed out after 10 seconds for URL: {url}")
            except requests.exceptions.ConnectionError:
                logger.error(f"Connection error occurred while trying to reach: {url}")
            except requests.exceptions.RequestException as e:
                logger.error(f"An unexpected error occurred: {e}")

            return None
        
    def get_user(self, user_id):
        url = self.base_url + self.endpoint + f"/{user_id}"

        logger.info(f"Sending GET request for user ID {user_id} to: {url}")

        try:
            response = requests.get(url, timeout=10)

            logger.info(f"Status code: {response.status_code}")
            logger.info(
                f"Response time: {response.elapsed.total_seconds()} seconds"
            )

            return response

        except requests.exceptions.Timeout:
            logger.error(f"Request timed out after 10 seconds for URL: {url}")
        except requests.exceptions.ConnectionError:
            logger.error(
                f"Connection error occurred while trying to reach: {url}"
            )
        except requests.exceptions.RequestException as e:
            logger.error(f"An unexpected error occurred: {e}")

        return None

    def create_user(self, user_data):
        url = self.base_url + self.endpoint

        logger.info(f"Sending POST request to create a user: {url}")

        try:
            response = requests.post(url, timeout=10, json=user_data)

            logger.info(f"Status code: {response.status_code}")
            logger.info(
                f"Response time: {response.elapsed.total_seconds()} seconds"
            )

            return response

        except requests.exceptions.Timeout:
            logger.error(f"Request timed out after 10 seconds for URL: {url}")
        except requests.exceptions.ConnectionError:
            logger.error(
                f"Connection error occurred while trying to reach: {url}"
            )
        except requests.exceptions.RequestException as e:
            logger.error(f"An unexpected error occurred: {e}")

        return None
