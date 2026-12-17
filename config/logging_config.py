import logging

logging.basicConfig(
    level=logging.INFO,
    filename="logs/api.log",
    format="%(asctime)s | %(levelname)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)