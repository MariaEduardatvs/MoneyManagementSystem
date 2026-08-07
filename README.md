# Money Management System

## Project Description

The Money Management System is a software engineering project developed using the Scrum framework.

The objective of the system is to help users manage their personal finances through a simple and intuitive platform.

The system will provide the following core features:

- Expense Tracking
- Budget Monitoring
- Subscription Monitoring

This project is being developed as part of the Software Engineering module.

The project milestones are:
1. Checkpoint 1: Scrum Planning
2. Prototype Development
3. Final Submission

---

# Technologies Used

The following technologies and tools will be used during the project:

- Git
- GitHub
- Scrum
- Programming language (Front and backend): Python
- Database: MySQL

---

# Team Members

| Name                | Role                     |
| ------------------- | ------------------------ |
| Maria Eduarda Berti | Developer                |
| Piotr Konkol        | Developer / Scrum Master |
| Kripa Shrestha      | Developer                |

---

# Git Workflow

The project follows a feature branching strategy.

## Main Branches

### main

Contains the stable version of the project.

### development

Contains the latest integrated development work before merging into the main branch.

## Feature Branches

Each team member develops their assigned functionality in a separate feature branch.

Examples:

```
feature/expense-tracking
feature/budget-monitoring
feature/subscription-monitoring
```

### Workflow

1. Create a feature branch from **development**.
2. Develop the assigned functionality.
3. Submit a Pull Request to **development**.
4. Review and test the implementation.
5. Merge **development** into **main** when the sprint is completed.

---

# Configuration Instructions

## Installation

Requirements:

- Python
- Tkinter
- Pytest

## How to Run

Clone repository:

git clone https://github.com/MariaEduardatvs/MoneyManagementSystem

Run application:

python main.py

## Testing

Run tests:

python -m pytest tests -v

---

# Repository Structure

```
MoneyManagementSystem/
Main.py
    - GUI/
        subscription_screen.py
        expense_screen.py
        budget_screen.py
    - tests/
        test_subscription.py
        test_expense.py
        test_budget.py
    - Documentation/
        Testing_Plan.pdf
        MMSystemPresentationSlide.pptx
    - Screenshots/
README.md
```

---

## Features

### Budget Management

- Add budgets
- Edit budgets
- Delete budgets

### Expense Tracking

- Add expenses
- Categorise expenses
- Edit/Delete expenses

### Subscription Monitoring

- Add subscriptions
- Calculate monthly subscription cost
- Edit/Delete subscriptions

## Branching Strategy

main:
Final stable version

development:
Integration branch

feature:
Individual feature development
