
import logging

logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ],
    force=True
)

# Different logging levels
logging.debug("Contact Book program started.")
logging.info("Contact added successfully.")
logging.error("Contact not found!")

print("Check app.log for saved logs.")
