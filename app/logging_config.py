import logging
import sys

from app.config import settings

def configure_logging() -> None:
	logger =   logging.getLogger("taskflow")
	logger.setLevel(settings.log_level)

	if not logger.handlers:
		handler = logging.StreamHandler(sys.stdout)

		formatter =logging.Formatter(
			"%(asctime)s | %(levelname)s | "
			"%(name)s | %(message)s"
		)

		handler.setFormatter(formatter)
		logger.addHandler(handler)
	logger.propagate = False

