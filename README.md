# Automated CI/CD Pipeline for Dockerized Web App
## (Project In Progress)

## Overview
This project is an end-to-end DevOps implementation, where a Python Flask web application is containerized using Docker and deployed to AWS EC2
via an automated CI/CD pipeline using GitHub Actions.

    > Note: This project is currently in progress. 
    > Core application and infrastructure setup is complete. 
    > CI/CD pipeline integration is ongoing.






1.PYTHON FLASK
    I have used Flask since it is lightweight Python web framework to build the backend web application. The python Flask web app has three endpoints, 
              1.Homepage(@app.route('/')),
              2.Status Check(@app.route('/status')),
              3.About(@app.route('/about'))--->returns project metadata in JSON format


2.THE DOCKETFILE
    The custom Dockerfile was written using Python:3.11-slim as base image. Port 5000 is exposed because Flask by default runs on port 5000,which is the door through 
    which all incoming web traffic enters the application.The CMD instruction to ensure that python.py runs automatically the moment the container starts, so no manaual
    intervention is needed to launch the application. A copy instruction is used to copy requirements.txt file and followed by installing Flask and dependencies inside container.
        -->This bundles the app, Python version and all dependencies together into one portable unit, application behaves identically whether running on any
           other machine making deployment completely environment-independent.


3.AWS EC2, AWS VPC SECURITY GROUPS, INTERNET GATEWAY
    Lunched a virtual server on AWS called EC2 (Elastic Compute Cloud) running Amazon Linux 2023 operating system. This is the actual machine on the internet where your Docker 
    container will live and run 24/7. You chose t3.micro because it is free tier eligible.
    Security group is configured by two inbound rules:
    Port 22 (SSH) — so you can remotely connect and manage the server
    Port 5000 (Custom TCP) — so users can access your Flask application from their browser
    Internet Gateway and route table configured for EC2 internet connectivity, to send all outgoing traffic to internet gateway.

4.DOCKER HUB REPO
   Docker Hub repository created for image storage


    STILL PENDING
     >Install Docker on EC2
     >Create GitHub Actions workflow
     >Test full CI/CD pipeline
     >App live on public URL

   
