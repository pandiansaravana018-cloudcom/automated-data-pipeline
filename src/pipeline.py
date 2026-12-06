
import logging

from src.extract import extract_data
from src.transform import transform_data
from src.load import load_data


# Configure logging
logging.basicConfig(
    filename="logs/pipeline.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    force=True
)


def run_pipeline():

    try:
        logging.info("Pipeline started")

        data = extract_data()
        logging.info("Data extracted successfully")

        clean_data = transform_data(data)
        logging.info("Data transformed successfully")

        load_data(clean_data)
        logging.info("Data loaded successfully")

        logging.info("Pipeline completed successfully")

    except Exception:
        logging.exception("Pipeline failed")


if __name__ == "__main__":
    run_pipeline()
