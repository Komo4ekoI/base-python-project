from app import __version__, log
from app.utils.custom_logger import CustomLogger

log.setup()


async def main():
    logger = CustomLogger("Main")
    logger.info("Hello from the main function! Version: " + __version__)


if __name__ == "__main__":
    import asyncio

    asyncio.run(main())
