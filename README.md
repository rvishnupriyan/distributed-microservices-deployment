Distributed Microservices Deployment Pipeline
Microservices • Docker • SSH • Automation • Rollback • Traffic Analysis

1. Problem Statement
The goal of this project is to design and implement a distributed microservices deployment pipeline using Docker containers running on separate Ubuntu VMs.
  •	Each microservice must:
  •	Be deployed automatically using SSH
  •	Expose its own API endpoint
  •	Communicate securely using SSH tunnels
  •	Support rollback
Provide logs and network traffic analysis using Wireshark/tcpdump

2. Git Workflow
  •	Created a main branch in the central repository.
  •	Granted read + write access to all 4 team members.
  •	Team members commit and push changes to the repository.
  •	Each microservice and deployment script is maintained in dedicated folders.

3. Use Case
This project simulates a real DevOps production environment where:
  •	Applications run on multiple servers
  •	Deployment is automated using SSH and scripts
  •	Microservices communicate securely across machines
  •	Network traffic is captured and analyzed
  •	Rollbacks can be performed instantly in case of failure
It models how DevOps teams deploy, maintain, test, and monitor distributed systems.

4. Introduction
The system consists of three microservices:
  •	User Service
  •	Product Service
  •	Notification Service
Each microservice runs on a different VM and inside a separate Docker container.
Inter-service communication is routed through secure SSH tunnels instead of exposing open network ports.
API communication is validated using curl, and network packets are captured and analyzed using Wireshark or tcpdump.

5. What We Did
  •	Created Git repository and granted access to all team members
  •	Built 3 Ubuntu VMs using VirtualBox
  •	Installed Docker and containerized all three microservices
  •	Developed automated deployment scripts using SSH
  •	Established secure communication using SSH tunnels
  •	Performed packet capturing and network traffic analysis
  •	Implemented rollback using previous Docker image tags
  •	Documented full workflow

6. Objectives
  •	Containerize all three microservices
  •	Deploy each microservice to its own VM
  •	Automate deployment using SSH and shell scripts
  •	Secure communication between services using SSH tunneling
  •	Capture and analyze network traffic
  •	Maintain version control and rollback capability
  •	Provide complete documentation of the process

7. Architecture Overview (Text-Only)
  •	VM1: Runs User Service (port 5000 → exposed as 8001)
  •	VM2: Runs Product Service (port 5001 → exposed as 8002)
  •	VM3: Runs Notification Service (port 5002 → exposed as 8003)
Communication flow:
  •	User Service communicates with Product Service
  •	Product Service communicates with Notification Service
  •	All communication happens securely through SSH tunnels.

8. Tools Used
  •	Ubuntu Virtual Machines
  •	Docker & Docker Engine
  •	SSH + SCP
  •	Git & GitHub
  •	Wireshark / tcpdump
  •	curl
  •	VS Code
9. VM Setup
Installed Docker on all three VMs:
  1. sudo apt update
  2. sudo apt install docker.io -y
  3. sudo systemctl enable docker
Created user directories and uploaded microservice code via SCP.
10. Microservices
Each microservice includes:
  •	app.py → Python Flask API
  •	Dockerfile → Defines container build steps
  •	requirements.txt → Python dependencies
Each microservice is isolated and exposes its own endpoint.
11. Deployment via SSH
Copy files to remote VM:
  1. scp -r user-service ubuntu@VM1_IP:/home/ubuntu/
Build Docker image on remote VM:
  2. ssh ubuntu@VM1_IP "cd user-service && docker build -t user-service ."
Run the container:
  3. ssh ubuntu@VM1_IP "docker run -d -p 8001:5000 user-service"
Repeat similar instructions for Product Service and Notification Service.

12. SSH Tunnel Setup
Used SSH port forwarding to enable secure communication:
  1. ssh -L 6000:localhost:5000 ubuntu@VM1_IP
This allows the service to be accessed locally via:
  2. http://localhost:6000
Similar tunnels were created for product and notification services.

13. Wireshark / tcpdump Testing
Captured network traffic using:
  1. sudo tcpdump -i any -w capture.pcap
The file was then opened in Wireshark to analyze:
  •	HTTP request/response flow
  •	Encrypted SSH tunnel traffic
  •	Service-to-service communication

14. API Testing
Verified API functions using curl:
1.	curl http://localhost:6000/users/10
Tests were performed for all three microservice endpoints.

15. Rollback Process
List available images:
  1. docker images
Run previous version:
  2. docker run user-service:<old_version_tag>
Rollback scripts automate the process and restore the last working image.

16. Conclusion
  •	This project successfully implemented:
  •	Distributed microservice deployment
  •	Dockerized containers across multiple VMs
  •	Automated SSH-based deployment
  •	Secure communication using SSH tunnels
  •	API traffic analysis with Wireshark
  •	Rollback and version control
  •	Team collaboration through Git
The pipeline demonstrates real DevOps practices for managing distributed applications professionally and efficiently.

