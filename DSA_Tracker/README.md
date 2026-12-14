# DSA Tracker

A Python-based application to keep track of solved DSA problems.

## Features
- Add new DSA problems.
- View all saved problems.
- Search problems by name.
- Update problem details such as approach, difficulty, and help taken.
- Automatically update the revision date when a problem is edited.
- Delete problems.
- Store problem records using SQLite.

## Technologies Used
- Python
- SQLite3

## How to Run
1. Clone the repository.
2. Navigate to the project directory.
3. Run the following command:

```bash
python app.py
```

## Database
The application uses SQLite to store problem details, including problem name, platform, approach, difficulty, date solved, revision date, and whether help was taken.

## Future Improvements
- Develop a graphical user interface using Tkinter.
- Add filtering by topic and difficulty.
- Improve search and revision tracking.
