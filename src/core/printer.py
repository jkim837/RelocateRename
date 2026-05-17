from core.logger import main_logger, review_logger


def log_certain(item, destination):
    main_logger.info(f"[CERTAIN]    {item.name:<30} →   {destination.name:<20}")
    print(f"[CERTAIN]    {item.name:<30} →   {destination.name:<20}")


def log_uncertain(item, destination):
    main_logger.info(f"[UNCERTAIN]  {item.name:<30} →   {destination.name:<20}")
    review_logger.info(f"[UNCERTAIN]  {item.name:<30} →   {destination.name:<20}")
    print(f"[UNCERTAIN]  {item.name:<30} →   {destination.name:<20}")


def log_unmatched(item, unmatched_folder):
    main_logger.info(f"[UNMATCHED]  {item.name:<30} →   {unmatched_folder.name:<20}")
    review_logger.info(f"[UNMATCHED]  {item.name:<30} →   {unmatched_folder.name:<20}")
    print(f"[UNMATCHED]  {item.name:<30} →   {unmatched_folder.name:<20}")