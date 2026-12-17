import logging

logging.basicConfig(level=logging.DEBUG, #日志等级过滤
                    format="%(asctime)s - %(levelname)s - %(message)s",
                    filename='app.log',
                    encoding='utf-8')

logging.debug('这是一条调试信息')
logging.info('模型加载成功')
logging.warning('图片质量较差')
logging.error('图片读取失败')
logging.critical('程序发生严重错误')