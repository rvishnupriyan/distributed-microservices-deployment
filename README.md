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