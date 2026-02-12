import logging
import os

def setup_logger():
    log_file = os.path.join(os.getcwd(), "trading_bot.log")

    logging.basicConfig(
        filename=log_file,
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(message)s",
        filemode="a"
    )

    logging.info("Logger initialized.")
