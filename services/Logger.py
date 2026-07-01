import logging
import sys


class Logger:
    _logger = None

    @classmethod
    def get_logger(cls):
        if cls._logger:
            return cls._logger

        logger = logging.getLogger("url-shortener")
        logger.setLevel(logging.INFO)

        if not logger.handlers:
            formatter = logging.Formatter(
                "[%(asctime)s] %(levelname)s | %(message)s",
                "%Y-%m-%d %H:%M:%S"
            )

            console = logging.StreamHandler(sys.stdout)
            console.setFormatter(formatter)

            logger.addHandler(console)

        cls._logger = logger
        return logger

    @classmethod
    def info(cls, message: str):
        cls.get_logger().info(message)

    @classmethod
    def warning(cls, message: str):
        cls.get_logger().warning(message)

    @classmethod
    def error(cls, message: str):
        cls.get_logger().error(message)

    @classmethod
    def debug(cls, message: str):
        cls.get_logger().debug(message)

    @classmethod
    def exception(cls, message: str):
        cls.get_logger().exception(message)