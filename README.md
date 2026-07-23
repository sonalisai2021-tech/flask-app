# 🚀 Flask CI/CD Pipeline using Jenkins, Docker & AWS EC2

> **An End-to-End DevOps Project demonstrating Continuous Integration and Continuous Deployment (CI/CD) using Jenkins, Docker, GitHub Webhooks, and AWS EC2.**

---

## 📌 Project Overview

This project automates the deployment of a Flask web application.

Whenever a developer pushes code changes to GitHub, Jenkins automatically triggers a CI/CD pipeline, builds a new Docker image, removes the old container, and deploys the latest version of the application.

---

## 🛠️ Tech Stack

| Technology          | Purpose                  |
| ------------------- | ------------------------ |
| ☁️ AWS EC2 (Ubuntu) | Hosting Jenkins & Docker |
| ⚙️ Jenkins          | CI/CD Automation         |
| 🐳 Docker           | Containerization         |
| 🔧 Git & GitHub     | Source Code Management   |
| 🔔 GitHub Webhooks  | Automatic Build Trigger  |
| 🐍 Flask            | Python Web Application   |
| 🐧 Linux            | Server Environment       |

---

# 🏗️ Project Architecture

```text
             Developer
                 │
            git push
                 │
                 ▼
      GitHub Repository
                 │
      GitHub Webhook Trigger
                 │
                 ▼
        Jenkins Pipeline
                 │
      Clone Latest Source Code
                 │
                 ▼
      Build Docker Image
                 │
                 ▼
     Stop Existing Container
                 │
                 ▼
    Remove Existing Container
                 │
                 ▼
      Run New Docker Container
                 │
                 ▼
     Flask Application Running
```

---

# ⚙️ Jenkins Pipeline Stages

✅ Clone Source Code

✅ Build Docker Image

✅ Stop Existing Container

✅ Remove Existing Container

✅ Deploy New Container

---

# 📂 Project Structure

```text
flask-app/
│
├── app.py
├── requirements.txt
├── Dockerfile
├── Jenkinsfile
├── README.md
└── images/
```

---

# 🐳 Docker Commands

```bash
docker build -t flask-app .
docker stop flask-container
docker rm flask-container
docker run -d -p 5000:5000 --name flask-container flask-app
```

---

# 🚀 CI/CD Workflow

```text
Code Change
     │
git push
     │
     ▼
GitHub Repository
     │
Webhook Trigger
     │
     ▼
Jenkins Pipeline
     │
Docker Build
     │
Deploy Container
     │
     ▼
Application Updated
```

---

# 📸 Project Screenshots

## Jenkins Pipeline Success

> Add screenshot here

---

## Docker Container Running

> Add screenshot here

---

## GitHub Repository

> Add screenshot here

---

## Flask Application Output

> Add screenshot here

---

# 🎯 Key Features

* ✅ Automated CI/CD Pipeline
* ✅ Dockerized Flask Application
* ✅ GitHub Webhook Integration
* ✅ Automated Docker Deployment
* ✅ Hosted on AWS EC2
* ✅ Zero Manual Deployment

---

# 📚 Key Learnings

* Jenkins Pipeline Creation
* Docker Image Management
* GitHub Webhooks
* CI/CD Automation
* AWS EC2 Deployment
* Linux Server Administration

---

# 👩‍💻 Author

**Sonali J**

Aspiring DevOps & Cloud Engineer

* GitHub: https://github.com/sonalisai2021-tech

---

⭐ If you found this project useful, feel free to star this repository!
