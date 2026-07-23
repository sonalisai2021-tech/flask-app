# 🚀 Flask CI/CD Pipeline using Jenkins, Docker & AWS EC2

> An End-to-End DevOps project that automates the deployment of a Flask web application using Jenkins, Docker, GitHub Webhooks, and AWS EC2.

---

## 📌 Project Overview

This project demonstrates an automated **Continuous Integration and Continuous Deployment (CI/CD)** pipeline for a Flask application.

Whenever a developer pushes code changes to the GitHub repository, Jenkins automatically triggers the pipeline, builds a new Docker image, and deploys the updated application inside a Docker container on an AWS EC2 instance.

---

## 🛠️ Technologies Used

| Technology         | Usage                           |
| ------------------ | ------------------------------- |
| ☁️ AWS EC2         | Hosting Jenkins and application |
| ⚙️ Jenkins         | CI/CD pipeline automation       |
| 🐳 Docker          | Application containerization    |
| 🔧 Git & GitHub    | Source code management          |
| 🔔 GitHub Webhooks | Automatic Jenkins trigger       |
| 🐍 Flask           | Web application framework       |
| 🐧 Ubuntu Linux    | Server environment              |

---

# 🏗️ Architecture

```text
              Developer
                  |
               Git Push
                  |
                  ▼
          GitHub Repository
                  |
          GitHub Webhook
                  |
                  ▼
          Jenkins Server
            (AWS EC2)
                  |
                  ▼
          Jenkins Pipeline
                  |
      -------------------------
      |           |           |
   Clone Code  Docker Build  Deploy
                  |
                  ▼
          Docker Container
                  |
                  ▼
        Flask Application
```

---

# ⚙️ CI/CD Pipeline Workflow

### 1. Code Push

Developer pushes application changes to GitHub.

### 2. Webhook Trigger

GitHub webhook sends a notification to Jenkins automatically.

### 3. Source Code Checkout

Jenkins downloads the latest source code from GitHub.

### 4. Docker Image Build

Jenkins creates a Docker image using the Dockerfile.

Command:

```bash
docker build -t flask-app .
```

### 5. Old Container Removal

Jenkins stops and removes the previous running container.

Commands:

```bash
docker stop flask-container
docker rm flask-container
```

### 6. Application Deployment

A new Docker container is created with the latest application changes.

Command:

```bash
docker run -d -p 5000:5000 --name flask-container flask-app
```

---

# 📂 Project Structure

```text
flask-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
└── README.md
```

---

# 🐳 Dockerfile Explanation

The application is containerized using Docker.

Dockerfile performs:

* Uses Python base image
* Creates application working directory
* Copies application files
* Installs required dependencies
* Runs Flask application

---

# ⚙️ Jenkins Pipeline Stages

The Jenkins pipeline contains the following stages:

✅ Clone Code from GitHub
✅ Build Docker Image
✅ Stop Existing Container
✅ Remove Old Container
✅ Deploy New Container

---

# 🚀 Deployment Environment

Application is deployed on:

* AWS EC2 Ubuntu Instance
* Jenkins Server
* Docker Runtime

Application runs on:

```
http://<EC2-Public-IP>:5000
```

---

# 🎯 Project Features

* Automated CI/CD deployment
* GitHub webhook integration
* Docker-based application deployment
* Jenkins pipeline automation
* Cloud-based deployment using AWS EC2
* Reduced manual deployment effort

---

# 📚 Key Learnings

Through this project, I gained practical experience in:

* Jenkins CI/CD pipeline configuration
* Docker image and container management
* GitHub webhook integration
* AWS EC2 server management
* Linux administration
* Automated application deployment

---

# 👩‍💻 Author

**Sonali J**

Aspiring DevOps Engineer

GitHub:
https://github.com/sonalisai2021-tech
