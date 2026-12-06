# BrewVote — Coffee Rating Application (Task 3)
A Flask polling website with persistent SQLite vote counts. Each successful button click increments the selected coffee by one. No login is required by the assignment.

## Windows / VS Code
1. Extract the ZIP. Double-click CoffeeRating.code-workspace (requires VS Code installed and associated with workspace files), or open the folder using File > Open Folder.
2. Install Python 3 if missing. In the VS Code terminal run `python -m pip install -r requirements.txt` then `python app.py`.
3. Open http://127.0.0.1:5000 in your browser. Alternatively double-click START_WEBSITE.bat (refresh browser if it opens before server starts).
4. Click Vote, refresh, and restart the server to verify persistence. The database is created automatically next to app.py. Stop with Ctrl+C.

## Submission
Upload the extracted source files to a GitHub repository, or record a screen demonstration and submit its link. Do not upload coffee.db unless you want to share local vote counts. This app is intended for local demonstration, not production deployment.
