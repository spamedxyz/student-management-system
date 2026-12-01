

\# Student Management System



A Flask-based Student Management System developed for the Software Construction and Development semester project.



\## Features



\- Add, view, update and delete student records.

\- Validate student names and marks.

\- Calculate grades automatically.

\- REST API using Flask.

\- Unit testing using unittest.

\- GitHub Actions continuous integration.

\- Sequential, threaded and asynchronous job processing.



\## Requirements



\- Python 3

\- Flask



\## Installation



```bash

pip install -r requirements.txt

```



\## Run the application



```bash

python app.py

```



Open http://127.0.0.1:5000 in a browser.



\## Run tests



```bash

python -m unittest discover -s tests -v

```



\## API endpoints



| Method | Endpoint | Purpose |

|---|---|---|

| GET | /students | View students |

| POST | /students | Add student |

| PUT | /students/<id> | Update student |

| DELETE | /students/<id> | Delete student |

| GET | /grade?mark=85 | Calculate grade |

| GET | /process?mode=sequential | Sequential processing |

| GET | /process?mode=threaded | Threaded processing |

| GET | /process?mode=async | Async processing |




## Student API
- GET /students: View all students.
- POST /students: Add a student.
- PUT /students/<id>: Update a student.
- DELETE /students/<id>: Delete a student.
- GET /grade?mark=85: Calculate a grade.
- GET /process?mode=sequential: Run sequential jobs.
- GET /process?mode=threaded: Run threaded jobs.
- GET /process?mode=async: Run asynchronous jobs.
