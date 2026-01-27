# GitHub User Activity CLI

A simple command-line tool to fetch and display a GitHub user's recent public activity using the GitHub API.
(`https://roadmap.sh/projects/github-user-activity`)

## Features 
- Fetches recent activity for a specified GitHub username.
- Displays events like pushes, issue actions, stars, .. in a user-friendly format.
- Handles errors gracefully (e.g., network issues).
- Built with Python's standard library (no external dependecies).

## Requirements
- Python 3.x
- Internet connection to access the GitHub API

## Installation
1. Clone this repository:
   ```bash
   git clone https://github.com/Eyob49/Github_activity-cli.git
   ```
2. Navigate to the project folder:
   ```bash
   cd Github-activity-cli
   ```
## Usage
Run the script with a GitHub username as an argument
```bash
python github-activity-cli.py <username>
```
### Example:
```bash
python github-activity-cli.py kamranahmedse
```
### Output:
Recent activity for kamranahmedse:
- 🐛 Closed issue in kamranahmedse/developer-roadmap
- ⭐ Starred repository: humblepenguinn/mv
- 📦  Pushed 1 commit(s) to kamranahmedse/developer-roadmap

## Error Handling
- Invalid username: Shows an error message (e.g., "User not found).
- Network issues: Displays "Failed to connect to GitHub API".
- No activity: Shows "No recent activity found for <username>".</username>

## License
MIT License (see LICENSE file for details).

## Acknowledgments
Built as a project to practice python, API handling, and CLI development.
