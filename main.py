"""GROUP 5: CANTEEN FOOD FEEDBACK - Two classes and feedback.txt."""


class FoodFeedback:
    """One student's rating and comment about one food item."""

    def __init__(self, feedback_id, student_name, food_name, rating, comment):
        self.feedback_id = feedback_id
        self.student_name = student_name
        self.food_name = food_name
        self.rating = rating
        self.comment = comment

    def display(self):
        print(f"{self.feedback_id} | {self.student_name} | {self.food_name} | "
              f"Rating: {self.rating}/5 | {self.comment}")


class FeedbackSystem:
    """Stores many FoodFeedback objects in one list."""

    def __init__(self):
        self.feedback_list = []
        self.load_feedback()

    def load_feedback(self):
        try:
            with open("feedback.txt", "r", encoding="utf-8") as file:
                for line in file:
                    parts = line.strip().split("|")
                    if len(parts) == 5 and parts[3].isdigit():
                        rating = int(parts[3])
                        if 1 <= rating <= 5:
                            feedback = FoodFeedback(parts[0], parts[1],
                                                    parts[2], rating, parts[4])
                            self.feedback_list.append(feedback)
        except FileNotFoundError:
            pass

    def save_feedback(self):
        with open("feedback.txt", "w", encoding="utf-8") as file:
            for feedback in self.feedback_list:
                file.write(f"{feedback.feedback_id}|{feedback.student_name}|"
                           f"{feedback.food_name}|{feedback.rating}|{feedback.comment}\n")

    @staticmethod  # added static to ask_text and ask_rating method because self is never used
    def ask_text(prompt):
        while True:
            value = input(prompt).strip()
            if value and "|" not in value:
                return value
            print("Please enter non-empty text without |.")

    @staticmethod
    def ask_rating():
        while True:
            try:
                rating = int(input("Rating (1 to 5): "))
                if 1 <= rating <= 5:
                    return rating
            except ValueError:
                pass
            print("Please enter a whole number from 1 to 5.")

    def add_feedback(self):
        name = self.ask_text("Student name: ")
        food = self.ask_text("Food item: ")
        rating = self.ask_rating()
        comment = self.ask_text("Short comment: ")
        feedback_id = f"F{len(self.feedback_list) + 1:03d}"
        self.feedback_list.append(FoodFeedback(feedback_id, name, food,
                                               rating, comment))
        self.save_feedback()
        print(f"Feedback {feedback_id} saved.")

    def view_all(self):
        if not self.feedback_list:
            print("No feedback yet.")
        for feedback in self.feedback_list:
            feedback.display()

    def search_food(self):
        query = self.ask_text("Part of food name: ").lower()
        found = False
        for feedback in self.feedback_list:
            if query in feedback.food_name.lower():
                feedback.display()
                found = True
        if not found:
            print("No feedback for that food item.")

    def view_rating_group(self, group: str): #added str to let PyCharm know group is string
        found = False
        positive_count=0
        low_count = 0
        for feedback in self.feedback_list:
            if group == "positive" and feedback.rating >= 4:
                feedback.display()
                found = True
                positive_count += 1
            elif group == "low" and feedback.rating <= 2:
                feedback.display()
                found = True
                low_count += 1
        if group == "positive":
            print(f"Positive feedback count: {positive_count}")
        if not found:
            print("No matching feedback.")
        if group == "low":
            print(f"Total low-rated feedback: {low_count}")

    def show_average(self):
        # Display the total number of feedback records
        print(f"Number of feedback records: {len(self.feedback_list)}")

        if not self.feedback_list:
            print("No feedback yet: average not available.")
            return
        total = 0
        for feedback in self.feedback_list:
            total += feedback.rating
        average = total / len(self.feedback_list)
        print(f"Overall average rating: {average:.2f} / 5")

    def start(self):
        while True:
            print("\n=== CAMPUS CANTEEN FEEDBACK ===")
            print("1. Add feedback\n2. View all\n3. Search by food name")
            print("4. Positive ratings (4-5)\n5. Low ratings (1-2)")
            print("6. Overall average\n7. Exit")
            choice = input("Choose 1-7: ").strip()
            if choice == "1":
                self.add_feedback()
            elif choice == "2":
                self.view_all()
            elif choice == "3":
                self.search_food()
            elif choice == "4":
                self.view_rating_group("positive")
            elif choice == "5":
                self.view_rating_group("low")
            elif choice == "6":
                self.show_average()
            elif choice == "7":
                print("Goodbye!")
                break
            else:
                print("Invalid menu choice.")


system = FeedbackSystem()
system.start()
