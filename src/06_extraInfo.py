from loguru import logger

# logger.remove()
logger.add("logs/06_extraInfo.log", level="INFO",
    format="{time} | {level} | {message} | {name} | {function} | {line} | {extra}") # 只會輸出 info 以後等級的 log

child = logger.bind(foo="bar", hello="world")

logger.info("This is an info message")
logger.debug("This is a debug message")
logger.trace("This is a trace message")
logger.warning("This is a warning message")
logger.error("This is an error message")
logger.critical("This is a critical message")

child.info("msg from child")

with logger.contextualize(programmer = "Albert", language = "Python"):
    logger.info("msg from contextualize")
    logger.debug("msg from contextualize")
    logger.trace("msg from contextualize")
    logger.warning("msg from contextualize")
    logger.error("msg from contextualize")
    logger.critical("msg from contextualize")

@logger.contextualize(bar="baz")
def test():
    logger.info("msg from test")

test()