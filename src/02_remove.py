from loguru import logger

# 指定輸出的檔案
logger.remove() # 加在 add 之前就可以不在 terminal 輸出
logger.add("logs/02_remove.log") # 會回傳 handler id，可以透過 handler id 來移除 log

''' 另一種移除 log 的方式 '''
# handler_id = logger.add("logs/02_remove.log")
# logger.remove(handler_id) # 移除 log

logger.info("This is an info message")