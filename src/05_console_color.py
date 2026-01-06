from loguru import logger
import sys

logger.remove()

# logger.add(sys.stdout, format="{time} | {level} | <green>{message}</green> | {name} | {function} | {line}") # 只會輸出 info 以後等級的 log
logger.add(sys.stdout, format="{time} | {level} | <level>{message}</level> | {name} | {function} | {line}") # 只會輸出 info 以後等級的 log


logger.info("This is an info message")
logger.debug("This is a debug message")
logger.trace("This is a trace message")
logger.warning("This is a warning message")
logger.error("This is an error message")
logger.critical("This is a critical message")