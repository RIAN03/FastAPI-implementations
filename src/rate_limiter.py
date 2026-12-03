import time

from fastapi import HTTPException
from src.config import settings


# a


# Store request timestamps
#
# Example:
# {
#     "user1": [100.2, 105.3, 110.4]
# }
request_history: dict[str,list[float]] = {}


def check_rate_limit(client_id: str):

    # Current Unix timestamp
    current_time = time.time()

    # Create history for new user
    if client_id not in request_history:

        request_history[client_id] = []

    # Remove requests older than
    # the current time window
    request_history[client_id] = [

        timestamp

        for timestamp in request_history[client_id]

        if current_time - timestamp < settings.rate_window_second
    ]

    # Count recent requests
    request_count = len(
        request_history[client_id]
    )

    # Too many requests?
    if request_count >= settings.rate_limit:

        raise HTTPException(
            status_code=429,
            detail="Too many requests"
        )

    # Record current request
    request_history[client_id].append(
        current_time
    )
