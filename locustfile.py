
from locust import HttpUser, task, between
import random

class PollingUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def check_order_status(self):
        order_id = random.randint(1, 50)
        self.client.get(
            f"/status/{order_id}",
            name="/status/{order_id}"
        )

class SSEUser(HttpUser):
    wait_time = between(1, 2)

    @task
    def connect_to_stream(self):
        order_id = random.randint(1, 50)
        with self.client.get(
            f"/stream/{order_id}",
            name="/stream/{order_id}",
            stream=True,
            timeout=20
        ) as response:
            event_count = 0
            for line in response.iter_lines(decode_unicode=True):
                if line and line.startswith("data:"):
                    event_count += 1
                    if event_count == 2:
                        break

            if event_count < 2:
                response.failure("No status-change event received")
