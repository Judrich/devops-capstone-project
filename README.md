# DevOps Capstone Project — Accounts Microservice

![Build Status](https://github.com/Judrich/devops-capstone-project/actions/workflows/ci-build.yaml/badge.svg)

RESTful Accounts service built with Flask, tested with nose/pytest, linted with flake8, containerized with Docker, and deployed to Kubernetes.

## Endpoints
- `POST /accounts` — Create an account
- `GET /accounts` — List all accounts
- `GET /accounts/<id>` — Read an account
- `PUT /accounts/<id>` — Update an account
- `DELETE /accounts/<id>` — Delete an account
