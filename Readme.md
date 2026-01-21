# SOA Weather System

## Course Information
**Course:** Parallel and Distributed Systems (Fall 2025)  
**Resource Person:** Dr. Nadeem Q. Mehmood  
**Assignment:** Assignment-03 (SOA Architecture)

---

## Project Overview
This project demonstrates **Service-Oriented Architecture (SOA)** using Python.  
The system consists of **two independent services**:

1. **Client Service** – Sends weather temperature data (JSON) to the server.  
2. **Server Service** – Receives the data, calculates average, minimum, and maximum temperatures, and returns the results in JSON format.

---

## Architecture
![Architecture Diagram](An_architecture_diagram_illustrates_the_Service-Or.png)

- **Client Service:** Acts as a service consumer  
- **Server Service:** Acts as a service provider  
- **Communication:** JSON messages over HTTP  
- **Framework:** FastAPI  
- **Server:** Uvicorn ASGI server

---

## Data Flow Example

### Request (Client → Server)
```json
{
  "temperatures": [25, 30, 28, 35, 32]
}
Response (Server → Client)
json
Copy code
{
  "average": 30.0,
  "minimum": 25,
  "maximum": 35
}