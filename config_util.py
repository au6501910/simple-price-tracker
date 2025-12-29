import os
from loguru import logger

# Get the directory of the current Python script
dir_path = os.path.dirname(os.path.realpath(__file__))


def get_proxy(num=0):
    with open(os.path.join(dir_path, "data/proxies.txt"), "r", encoding='utf-8') as file:
        proxy_list = file.readlines()

    if len(proxy_list) < num + 1 or proxy_list[num] is None:
        proxy = None
    else:
        proxy = {
            "http": proxy_list[num].strip(),
            "https": proxy_list[num].strip()
        }
    logger.debug(proxy)
    return proxy


def get_metamask():
    with open(os.path.join(dir_path, "data/metamask.txt"), "r", encoding='utf-8') as file:
        metamask_list = file.readlines()

    return metamask_list
