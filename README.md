# Teleco Churn Prediction

<p align="center">
  <b>A machine learning project for predicting telecom customer churn with a deployable FastAPI backend.</b>
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?style=for-the-badge&logo=python&logoColor=white" />
  <img src="https://img.shields.io/badge/FastAPI-API%20Backend-009688?style=for-the-badge&logo=fastapi&logoColor=white" />
  <img src="https://img.shields.io/badge/scikit--learn-ML%20Pipeline-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white" />
  <img src="https://img.shields.io/badge/Status-Project%20Ready-2E8B57?style=for-the-badge" />
</p>

## Overview

Customer churn prediction is one of the most valuable use cases in business analytics because it helps organizations identify customers who are likely to leave and act before revenue is lost.

This project focuses on the **Teleco Customer Churn** problem by combining:

- exploratory data analysis in Jupyter Notebook
- a trained machine learning pipeline for churn prediction
- a FastAPI backend to serve the project in an application-friendly way

The project is designed to be useful both as a portfolio project and as a practical starter template for deploying a machine learning model through an API.

## Key Highlights

- Built around a telecom churn prediction use case
- Includes a trained pipeline artifact for inference
- Provides a FastAPI application structure for serving the model
- Uses a real churn dataset for analysis and sampling
- Organized for GitHub presentation and future deployment work

## Project Workflow

The project follows a simple end-to-end machine learning workflow:

1. Explore and understand customer churn patterns using notebook-based analysis.
2. Prepare features and train a churn prediction pipeline.
3. Save the trained pipeline as a reusable artifact.
4. Expose the model and related utilities through a FastAPI backend.
5. Keep the project structured for collaboration, version control, and deployment.

## Tech Stack

- `Python`
- `Pandas`
- `Scikit-learn`
- `FastAPI`
- `Uvicorn`
- `Jupyter Notebook`

## Project Structure

```text
Teleco Churn Prediction/
|-- app/
|   |-- main.py
|   |-- schema.py
|-- Dataset/
|   |-- WA_Fn-UseC_-Telco-Customer-Churn.csv
|-- Notebooks/
|   |-- Churn Analysis Notebook.ipynb
|-- pipe/
|   |-- pipe.pkl
|-- requirements.txt
|-- README.md
|-- .gitignore
```

## Folder Details

- `app/` contains the FastAPI backend and request schema definitions
- `Dataset/` stores the telecom churn dataset used in the project
- `Notebooks/` contains the analysis notebook for experimentation and insights
- `pipe/` contains the serialized trained machine learning pipeline
- `requirements.txt` lists the Python dependencies needed to run the project

## API Endpoints

### `GET /`

Returns a welcome response from the API.

### `GET /trainingsample`

Returns a random sample of records from the telecom churn dataset.

## Installation

```powershell
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
```

## Run The Project

```powershell
uvicorn app.main:app --reload
```

After starting the server, open:

- `http://127.0.0.1:8000/`
- `http://127.0.0.1:8000/trainingsample`

## Why This Project Matters

Churn prediction helps businesses:

- identify customers at risk of leaving
- improve retention strategies
- reduce revenue loss
- support data-driven decision-making

This project demonstrates how machine learning can move beyond experimentation and into a deployable application workflow.

## Future Improvements

- add a prediction endpoint for live customer churn inference
- include model evaluation metrics in the README
- add input and output examples for the API
- deploy the API to a cloud platform
- add Docker support for easier deployment

## Contact Me

<p align="left">
  <a href="https://github.com/DA-Mohit-Yadav" target="_blank">
    <img src="https://img.shields.io/badge/GitHub-DA--Mohit--Yadav-181717?style=for-the-badge&logo=github" />
  </a>
  <a href="https://www.linkedin.com/in/mohit-yadav-0394b224a/" target="_blank">
    <img src="https://img.shields.io/badge/LinkedIn-Mohit%20Yadav-0A66C2?style=for-the-badge&logo=linkedin" />
  </a>
  <a href="mailto:mohitkaninwal12@gmail.com">
    <img src="https://img.shields.io/badge/Email-mohitkaninwal12%40gmail.com-D14836?style=for-the-badge&logo=gmail&logoColor=white" />
  </a>
</p>

If you'd like to collaborate, discuss machine learning projects, or connect professionally, feel free to reach out.
