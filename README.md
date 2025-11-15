# distributed-microservices-deployment
Microservices + Docker + SSH Deployment Pipeline Project
the application is splitted with the three microservices namely 
        * user
        * product
        * notifications
Port Numbers for the services are:
for user-service : 8001
for product-service : 8002
for notifications-service : 8003
by using SSH building a complete automated Deployment, testing, rollback, for the all the above three service namely user,product,notifications
after creating docker image for each 3 services then run those docker images on individual VMs
and then making connections between the VMs
The connections are  like:
    ----> user to product
    ----> product to notifications
we are trying to have the secure communication between the services with the help of ssh


---------------Documentation-----------

   Custom Application Deployment and Traffic Analysis Pipeline Documentation

1. Problem Statement
develop a complete deployment pipeline for a distributed application consisting of three microservices (User Service, Product Service, Notification Service), each running in separate Docker containers. Each service must expose an API endpoint and communicate with others over the internal Docker network.
2. Git Workflow
Branching, commits, documentation management.

3. Use Case
use case is to simulate how a real DevOps team deploys, secures, monitors, and maintains distributed microservices across multiple servers with full automation and network analysis.
4. Introduction
This project implements a complete deployment pipeline for a distributed microservices architecture consisting of User, Product, and Notification services. Each runs in a separate Docker container, deployed on three Ubuntu VMs. Inter-service communication is secured using SSH tunnels and validated using Wireshark.

5. What We Did
	First Created One Main Branch In Git and give Access for 4 members so then the remaining members can have Write and Read access to do changes in Git
	And then Created 3 VMs in Virtual Box for the 3 services namely 
	User service
	Product service
	Notification service

6. Objectives
- Containerize microservices
- Deploy each service to a separate VM
- Automate deployments with SSH
- Capture API traffic using Wireshark
- Implement rollback and Git versioning

7. Architecture
Three microservices:
- User Service (VM1, Port 5000)
- Product Service (VM2, Port 5001)
- Notification Service (VM3, Port 5002)

8. Tools Used
Ubuntu VMs, Docker, SSH, Git, Wireshark, curl, VSCode.

9. VM Setup
Install Docker:
sudo apt update
sudo apt install docker.io -y

10. Microservices
Each service includes app.py, Dockerfile, requirements.txt.

11. Deployment via SSH
Code upload:
scp -r user-service ubuntu@VM1_IP:/home/ubuntu/
Remote build:
docker build -t user-service .

12. SSH Tunnel Setup
ssh -L 6000:localhost:5000 ubuntu@VM1_IP

13. Wireshark Testing
Capture using:
sudo tcpdump -i any -w capture.pcap

14. API Tests
curl  http://localhost:6000/users/10

15. Rollback
docker run user-service:previous


16. Conclusion
Project successfully demonstrates container deployment, secure service communication, traffic validation, rollback, and documentation.

