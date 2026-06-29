# CHALLENGE: Protect the server availability.
# If the incoming requests exceed 5, block them with "429 Too Many Requests".

import time

def process_request(request_id):
    # --------------------------------------------------
    # TODO: Implement a simple Rate Limiter here.
    # If request_id > 5, return "429 Too Many Requests"
    # --------------------------------------------------
    
    # Simulate normal server processing time
    time.sleep(0.3) 
    return "200 OK - Content Delivered"

# Simulating a DoS (Denial of Service) attack with 10 rapid requests
print("--- Launching Server Simulation ---")
for i in range(1, 11):
    response = process_request(i)
    print(f"Request #{i} -> Server Response: {response}")

print("--- Simulation Finished ---")
