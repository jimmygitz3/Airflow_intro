# Project 01: Introduction to Workflow Orchestration with Apache Airflow

## 1. Project Overview

The purpose of this project is to develop a foundational understanding of Apache Airflow, including its installation, configuration, and execution of a simple Directed Acyclic Graph (DAG).

The project demonstrates how Apache Airflow can be used to define, execute, and monitor a Python-based workflow.

It consists of a single-task DAG that executes a Python function to print a welcome message and a confirmation message.

Successful execution was verified through the green success indicator in the Airflow user interface and by examining the task execution logs.

This project documents my initial practical experience with Apache Airflow and establishes a foundation for developing more advanced data engineering pipelines.

## 2. Technologies Used

| Technology | Version | Purpose |
|---|---|---|
| Python | 3.14.2 | Programming language |
| Apache Airflow | 3.4.1 | Workflow orchestration |
| GitHub Codespaces | Cloud development environment | Development and execution |
| Git | 2.56.0 | Version control |
| Visual Studio Code | Codespaces editor | Writing and editing Python files |

## 3. Project Objectives

The objectives of this project were to:

1. Install and configure Apache Airflow.
2. Create a Python file containing one DAG and one task.
3. Import the DAG into Airflow.
4. Execute the DAG manually.
5. Monitor task execution through the Airflow user interface.
6. Verify successful execution using task logs.

## 4. Project Architecture

The workflow consists of one DAG containing one Python task.

**Workflow sequence:**

1. Airflow discovers and imports the DAG definition.
2. The user manually triggers the DAG.
3. Airflow creates a DAG run.
4. The scheduler coordinates task execution.
5. The Python task executes and prints two messages.
6. Airflow records the execution status and logs.

**DAG ID:** `project_01_single_task`

**Task:** `welcome_message`

**Execution method:** Manual triggering

## 5. How the DAG Works

### 5.1 DAG Object

The DAG object defines the workflow and its configuration, including its unique identifier, start date, and scheduling settings.

It provides the structure within which tasks are organized and managed.

### 5.2 Scheduling Configuration

The parameter `schedule=None` disables automatic scheduling, allowing the DAG to be triggered manually when required.

The parameter `catchup=False` prevents automatic creation of missed scheduled runs when a timetable is configured.

### 5.3 Task Definition

The `@task` decorator converts the `welcome_message()` Python function into an Airflow task.

When executed, the function prints a welcome message and a confirmation message to the task logs.

### 5.4 DAG Execution

When the DAG is manually triggered through the Airflow user interface, Airflow creates a DAG run and schedules the task for execution.

Upon successful completion, the task status changes to green, indicating success.

The execution logs provide additional evidence that the Python function ran successfully.

## 6. Environment Setup

### Prerequisites

- A GitHub Codespace or compatible Linux development environment.
- A supported Python version.
- Git.
- Internet access to install Python packages.

### Installation Procedure

**Step 1: Create a virtual environment**

`python3 -m venv .venv`

**Step 2: Activate the virtual environment**

`source .venv/bin/activate`

**Step 3: Upgrade pip**

`python -m pip install --upgrade pip`

**Step 4: Install Apache Airflow**

For this project, Apache Airflow 3.4.1 was installed using pip with the official version-specific dependency constraints.

The installation must use a constraints file matching both the Airflow release and the Python minor version.

**Step 5: Verify installation**

`airflow version`

The installed version should be displayed.

**Step 6: Configure Airflow**

`export AIRFLOW_HOME="$HOME/airflow"`

**Step 7: Start Airflow**

`airflow standalone`

This starts the Airflow services required for local development and testing.

## 7. DAG Configuration

The DAG was created using the following configuration:

| Parameter | Value | Purpose |
|---|---|---|
| `dag_id` | `project_01_single_task` | Unique DAG identifier |
| `start_date` | January 1, 2026 | Scheduling reference date |
| `schedule` | `None` | Disables automatic scheduling |
| `catchup` | `False` | Disables scheduled catchup |
| `tags` | `portfolio`, `beginner` | Categorizes the DAG |

The DAG uses the Airflow TaskFlow API.

## 8. Running the Project

To execute the workflow:

1. Activate the Python virtual environment.
2. Start Apache Airflow using `airflow standalone`.
3. Open the Airflow web interface.
4. Navigate to the DAGs page.
5. Search for `project_01_single_task`.
6. Open the DAG.
7. Trigger a manual DAG run.
8. Monitor the execution status.
9. Open the task logs to verify the output.

## 9. Execution Results

**Execution status: SUCCESS**

The DAG was successfully imported into Apache Airflow and manually triggered through the web interface.

The `welcome_message` task completed successfully, as indicated by the green success status.

The task logs displayed the expected messages:

- Welcome to James's Data Engineering Portfolio!
- My first Apache Airflow DAG executed successfully.

These results confirmed that Airflow successfully executed the Python function.

## 10. Execution Evidence

The following screenshots provide evidence of successful execution.
### Screenshot 1: Successful DAG Execution

![Successful DAG Execution](project-01-single-task-dag/screenshots/dag_overview.png)

### Screenshot 2: Task Execution Logs

![Airflow Task Logs](project-01-single-task-dag/screenshots/message_log.png)

## 11. Challenges and Troubleshooting

### Challenge: DAG Not Appearing in Airflow

After creating the Python DAG file, the workflow initially did not appear in the DAG listing.

**Investigation:**

- Verified that the Python file existed in the project directory.
- Confirmed the Airflow DAG directory configuration.
- Verified the symbolic link connecting the project directory to Airflow's configured DAG directory.
- Discovered that the Airflow standalone session was no longer active.

**Resolution:**

Restarted the Airflow services using `airflow standalone`.

After restarting the services, Airflow successfully discovered and registered the DAG.

**Lesson learned:**

A Python DAG file existing in the configured directory does not automatically guarantee that the DAG has been processed and registered. The relevant Airflow services must be running and functioning correctly.

## 12. Key Learning Outcomes

Through this project, I gained practical experience in:

1. Installing and configuring Apache Airflow.
2. Working with Python virtual environments.
3. Understanding DAGs and tasks.
4. Creating a single-task DAG using the TaskFlow API.
5. Configuring manual workflow execution.
6. Understanding DAG discovery and registration.
7. Triggering and monitoring DAG runs.
8. Inspecting task execution logs.
9. Troubleshooting DAG discovery issues.
10. Organizing project files for version control.

## 13. Project Limitations

This project is an introductory workflow orchestration exercise rather than a complete data engineering pipeline.

It does not perform data extraction, transformation, loading, or data quality validation.

Its primary purpose is to demonstrate the fundamental concepts of Apache Airflow and establish a foundation for more advanced workflows.

## 14. Next Steps

The next project will introduce task dependencies by creating a DAG containing two Python tasks.

The second task will execute only after the first task completes successfully.

Subsequent projects will introduce practical data extraction, transformation, and loading operations.

## 15. References

- Apache Airflow Official Documentation: https://airflow.apache.org/docs/
- Apache Airflow Quick Start: https://airflow.apache.org/docs/apache-airflow/stable/start.html
- Apache Airflow Installation Guide: https://airflow.apache.org/docs/apache-airflow/stable/installation/index.html
- LinkedIn Learning: Hands-On Introduction to Data Engineering

---

**Project Status:** Completed and successfully executed.

**Author:** James Muigai

**Category:** Data Engineering | Workflow Orchestration | Apache Airflow