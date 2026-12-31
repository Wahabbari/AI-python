# Git and GitHub Fundamentals

## 1. Objective

The objective of this task was to understand version control and learn how to manage project code using Git and GitHub.

## 2. Git and GitHub

### Git

Git is a distributed version control system used to track changes in source code and manage different versions of a project.

### GitHub

GitHub is a cloud-based platform that hosts Git repositories and supports collaboration between developers.

## 3. Important Git Concepts

- **Repository:** A location where project files and their history are maintained.
- **Working Directory:** The folder containing the current project files.
- **Staging Area:** An area where changes are prepared before committing.
- **Commit:** A saved snapshot of staged changes.
- **Branch:** An independent line of development.
- **Remote:** A repository hosted on another system.
- **Origin:** The commonly used default name for a remote repository.
- **Merge:** Combines changes from different branches.
- **Pull Request:** A request to review and merge proposed changes.
- **Clone:** Creates a local copy of a remote repository.
- **HEAD:** A reference to the currently checked-out commit.
- **Merge Conflict:** Occurs when Git cannot automatically combine changes.

## 4. Git Commands Practised

### 4.1 Repository Initialisation

Initialises a new Git repository.

```bash
git init
```

### 4.2 Configure Git Identity

Configures the username and email used for commits.

```bash
git config --global user.name "wahabbari"
git config --global user.email "your-email@example.com"
```

### 4.3 Check Repository Status

Displays modified, staged, deleted, and untracked files.

```bash
git status
```

### 4.4 Add Files to Staging

Adds project changes to the staging area.

```bash
# Add all changes
git add .

# Add a specific file
git add README.md
```

### 4.5 Commit Changes

Saves staged changes in the local repository.

```bash
git commit -m "Initial commit"
```

### 4.6 View Commit History

Displays previous commits.

```bash
# Detailed commit history
git log

# Short commit history
git log --oneline

# Display branches and commit history
git log --oneline --all --graph
```

### 4.7 Add Remote Repository

Connects the local repository to GitHub.

```bash
git remote add origin https://github.com/Wahabbari/AI-python.git
```

### 4.8 Check Remote

Displays configured remote repositories.

```bash
git remote -v
```

### 4.9 Push Changes

Uploads local commits to GitHub.

```bash
git push origin main
```

### 4.10 Fetch Changes

Downloads remote updates without automatically merging them into the current branch.

```bash
git fetch origin
```

### 4.11 Pull Changes

Fetches and integrates changes from the remote repository.

```bash
git pull origin main
```

## 5. Git Branching

### 5.1 What is a Branch?

A branch is an independent line of development that allows developers to work on features, improvements, or experiments without directly changing the main branch.

The default primary branch in this repository is `main`.

### 5.2 List Branches

Displays available local branches.

```bash
# List local branches
git branch

# List local and remote branches
git branch -a
```

The asterisk (`*`) indicates the currently active branch.

### 5.3 Create a New Branch

Creates a new branch without switching to it.

```bash
git branch testing
```

### 5.4 Switch Between Branches

The `git switch` command changes the currently active branch.

```bash
# Switch to testing
git switch testing

# Switch back to main
git switch main
```

### 5.5 Create and Switch to a Branch

Creates a new branch and switches to it in one command.

```bash
git switch -c feature-name
```

### 5.6 Using Git Checkout

`git checkout` is an older, versatile command that can be used to switch branches and restore files.

```bash
# Switch to an existing branch
git checkout main

# Switch to testing
git checkout testing

# Create a branch and switch to it
git checkout -b new-feature
```

**Difference between `git switch` and `git checkout`:**

- `git switch` is designed specifically for switching branches.
- `git checkout` can switch branches and also restore files or check out specific commits.
- For everyday branch switching, `git switch` is generally clearer.

### 5.7 Rename a Branch

Renames the currently active branch.

```bash
git branch -m new-branch-name
```

### 5.8 Delete a Branch

Deletes a local branch that has already been merged.

```bash
git branch -d testing
```

Force-delete an unmerged branch:

```bash
git branch -D testing
```

Use force deletion carefully because it can discard unmerged branch work.

## 6. Branch Merging

Merging combines changes from one branch into another.

Example:

```bash
# Switch to main
git switch main

# Merge testing into main
git merge testing
```

The changes from `testing` are now integrated into `main`.

After confirming that the branch is no longer needed:

```bash
git branch -d testing
```

## 7. Understanding .gitignore

The `.gitignore` file specifies files and directories that Git should ignore.

Example:

```gitignore
# Python cache
__pycache__/
*.py[cod]

# Jupyter checkpoints
.ipynb_checkpoints/

# Virtual environments
.venv/
venv/

# Environment variables
.env
```

This helps keep the repository clean and prevents unnecessary or sensitive files from being tracked.

## 8. Repository Organisation

Created and worked with the GitHub repository:

**Repository:** AI-python

**URL:** https://github.com/Wahabbari/AI-python

Organised the project to separate notebooks, documentation, and practical Python projects.

## 9. Practical Activities

- Initialised and configured a local Git repository.
- Connected the local repository to GitHub.
- Practised adding, committing, pushing, fetching, and pulling changes.
- Created a separate branch named `testing`.
- Listed available branches using `git branch`.
- Switched between `testing` and `main` using `git switch`.
- Practised checking branch status and repository changes.
- Created a `.gitignore` file to exclude unnecessary files.
- Organised project notebooks and documentation into separate folders.

## 10. Key Learnings

- Understood the difference between Git and GitHub.
- Learned how Git tracks project changes.
- Understood the working directory, staging area, and commit process.
- Practised local and remote repository management.
- Learned how to create, list, switch, and delete branches.
- Understood the difference between `git switch` and `git checkout`.
- Learned the basic concept of branch merging.
- Understood the purpose of `.gitignore`.
