from loguru import logger

# Loguru 7 levels: DEBUG, INFO, SUCCESS, WARNING, ERROR, CRITICAL, TRACE

# trace
logger.trace("This is a trace message")

# debug
logger.debug("This is a debug message")

# info
logger.info("This is an info message")

# success
logger.success("This is a success message")

# warning
logger.warning("This is a warning message")

# error
logger.error("This is an error message")

# critical
logger.critical("This is a critical message")


# 指定輸出的檔案
logger.add("logs/msg.log")
logger.info("This is an info message")