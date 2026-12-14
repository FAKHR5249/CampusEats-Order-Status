
# Q4 - CampusEats Order Status Performance Evaluation

## 1. Objective
The objective is to compare Polling and Server-Sent Events (SSE) for delivering order status updates under different user loads.

## 2. Testing Configuration

| Parameter | Value |
|---|---|
| Total simulated orders | 50 |
| Polling interval | 1–2 seconds (Locust wait time) |
| SSE communication | Persistent HTTP connection |
| Load levels | 50, 100, 200 users |
| Testing tool | Locust |
| Backend | FastAPI |
| Server | Uvicorn |

## 3. Performance Results

Actual Locust statistics will be entered after reviewing the six test screenshots.

| Method | Users | Total Requests | Failures | Average Response Time | 95th Percentile |
|---|---:|---:|---:|---:|---:|
| Polling | 50 | Pending | Pending | Pending | Pending |
| Polling | 100 | Pending | Pending | Pending | Pending |
| Polling | 200 | Pending | Pending | Pending | Pending |
| SSE | 50 | Pending | Pending | Pending | Pending |
| SSE | 100 | Pending | Pending | Pending | Pending |
| SSE | 200 | Pending | Pending | Pending | Pending |

## 4. Observations
- Polling repeatedly requests the order status from the server.
- SSE maintains a connection and sends status updates when they occur.
- Performance must be evaluated using actual Locust statistics.
- The final recommendation will be based on measured results.

## 5. Conclusion
A final conclusion will be added after analyzing the actual performance results.
