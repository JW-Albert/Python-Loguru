from loguru import logger

logger.add("logs/07_exception.log", level="INFO", 
    format="{time} | {level} | {message} | {name} | {function} | {line} | {exception}") # 只會輸出 info 以後等級的 log

try:
    1 / 0
except Exception as e:
    logger.exception(e)

with logger.catch():
    1 / 0

with logger.catch(ZeroDivisionError, level="WARNING"):
    1 / 0

@logger.catch(ZeroDivisionError, level="WARNING")
def test():
    1 / 0

test()