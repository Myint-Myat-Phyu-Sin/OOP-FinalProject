# Group 5 - Campus Canteen Food Feedback

## Assignment type
The lecturer provides the complete working application. Your group must **understand, test, explain, document and make one small code modification per student**. You do not have to develop it from scratch. **UML is NOT required.** Git and GitHub **ARE required**.

## Files
- `main.py`: Python code containing the two classes `FoodFeedback` and `FeedbackSystem`.
- `feedback.txt`: text-file sample data. The application changes this file when data is added or updated.
- `STUDENT_ASSIGNMENT.docx` / `.pdf`: exact tasks, demo, small changes, GitHub, slides, report and tests.

## Run the system
1. Install Python 3.8 or newer (no additional packages are needed).
2. Open a terminal **in this folder** (same location as `main.py`).
3. Run: `python main.py` (on some systems: `python3 main.py`).
4. Use the numbered menu. Type the number and press Enter.
5. After adding/changing information, open `feedback.txt` to see the saved values.
6. Exit and restart to prove the updated data is preserved.

## Git and GitHub team workflow
1. Make one repository for your group and invite every member as a collaborator.
2. Clone the repository. Add the starting files and commit.
3. Work on `main.py` **one student at a time**. Before each edit: `git pull`.
4. After a working change: `git add .`, `git commit -m "Describe my change"`, `git push`.
5. Each student needs at least two meaningful commits: one for their small Python change and another for a genuinely useful README/code-explanation improvement.
6. Include the repository link and commit-history evidence in the group report.

## What to submit
- GitHub repository (including working code and sample data)
- Group PDF report (6-8 meaningful pages)
- Group PowerPoint presentation (8 slides, about 6-8 minutes)
- Live system demonstration; every member explains part of the code and their individual change

## Important
Do not add UML, a database, new classes, external libraries, or a GUI. Preserve the original features. The code includes beginner-friendly comments to help you study.


## Individual Code Modifications

Each group member completed one individual code modification to improve the original Food Feedback System.

### Student A - Display Total Feedback Records

Student A modified the `show_average()` method in the `FeedbackSystem` class. A print statement using `len(self.feedback_list)` was added to display the total number of feedback records.

The `len()` function counts how many feedback records are stored in the `feedback_list`. The feedback count is displayed before checking whether the list is empty. This allows the application to display zero when there are no feedback records, instead of skipping the count.

With this modification, users can see how many feedback records have been submitted as well as the overall average rating. It makes the average rating section more informative.

### Student B - Count Positive Feedback and Improve Code Readability

Student B modified the `view_rating_group()` method in the `FeedbackSystem` class. A variable named `positive_count` was added to count feedback records with a rating of 4 or 5. Whenever positive feedback is found, the count increases by one. After displaying the feedback records, the system prints the total number of positive feedback records.

This modification allows users to see how many positive feedback records have been submitted, making the feedback summary more informative.

Student B also made some code improvements to address PyCharm warnings. The `@staticmethod` decorator was added to the `ask_text()` and `ask_rating()` methods because they do not use the `self` parameter or access instance attributes. The `group: str` type hint was also added to the `view_rating_group()` method to indicate that the `group` parameter should be a string. These changes improve code readability and help PyCharm understand the intended use of the methods and parameters.

## Student C - Low-Rated Feedback Count

### Modification
I modified the view_rating_group() method to count and display the total number of low-rated feedback records.

- Initialize low_count to 0.
- Check for feedback with ratings of 1 or 2.
- Increase low_count by 1 for each matching record.
- Display the total count when option 5 is selected.

This modification helps users quickly identify the number of low-rated food reviews.

### Testing
Run the program, select option 5, and verify that the displayed count matches the number of low-rated feedback records.
