# import numpy as np
import matplotlib.pyplot as plt

class UserNotFoundError(Exception):
    pass

class User:
    def __init__(self, user_id, name, age):
        # """Initialize a User object with ID, name, and age."""
        self.user_id = user_id
        self.name = name
        self.age = age

    def __str__(self):
        """Return a string representation of the User."""
        return f"User[ID: {self.user_id}, Name: {self.name}, Age: {self.age}]"

class SmartDataManagementSystem:
    def __init__(self):
        """Initialize the SmartDataManagementSystem with an empty user list and file path."""
        self.users = []
        self.file_path = "user_data.txt"

    def add_user(self, user_id, name, age):
        """Add a new user to the system, preventing duplicate IDs."""
        if any(user.user_id == user_id for user in self.users):
            print(f"Error: User ID {user_id} already exists!")
            return
        new_user = User(user_id, name, age)
        self.users.append(new_user)
        self.save_to_file()
        print(f"User {name} added successfully!")

    def search_user(self, user_id):
        """Search for a user by ID; raise UserNotFoundError if not found."""
        for user in self.users:
            if user.user_id == user_id:
                return user
        raise UserNotFoundError(f"User with ID {user_id} not found.")

    def update_user(self, user_id, name=None, age=None):
        """Update a user's name and/or age by ID."""
        user = self.search_user(user_id)
        if name:
            user.name = name
        if age is not None:
            user.age = age
        self.save_to_file()
        print(f"User {user_id} updated successfully!")

    def delete_user(self, user_id):
        """Delete a user by ID."""
        user = self.search_user(user_id)
        self.users.remove(user)
        self.save_to_file()
        print(f"User {user_id} deleted successfully!")

    def analyze_ages(self):
        """Analyze user ages using NumPy and display statistics."""
        ages = np.array([user.age for user in self.users])
        if ages.size == 0:
            print("No users available for analysis.")
            return
        print(f"Average Age: {np.mean(ages):.2f}")
        print(f"Median Age: {np.median(ages):.2f}")
        print(f"Standard Deviation: {np.std(ages):.2f}")
        print(f"Maximum Age: {np.max(ages)}")
        print(f"Unique Ages: {set(ages)}")

    def plot_age_distribution(self):
        """Plot a bar chart of user age distribution using Matplotlib."""
        if not self.users:
            print("No users available to plot.")
            return
        ages = [user.age for user in self.users]
        bins = range(0, max(ages) + 11, 10)
        counts, edges = np.histogram(ages, bins=bins)
        
        plt.bar(edges[:-1], counts, width=9, align='edge', color='skyblue', edgecolor='black')
        plt.xlabel('Age Range')
        plt.ylabel('Number of Users')
        plt.title('User Age Distribution')
        plt.xticks(edges[:-1])
        plt.grid(axis='y', linestyle='--', alpha=0.7)
        plt.show()

    def save_to_file(self):
        """Save all users to a text file."""
        try:
            with open(self.file_path, "w") as file:
                for user in self.users:
                    file.write(f"{user.user_id},{user.name},{user.age}\n")
        except IOError as e:
            print(f"Error saving to file: {e}")

    def load_from_file(self):
        """Load users from a text file into the system."""
        try:
            with open(self.file_path, "r") as file:
                self.users = []
                for line in file:
                    user_id, name, age = line.strip().split(",")
                    self.users.append(User(user_id, name, int(age)))
        except FileNotFoundError:
            print("No existing data found. Starting fresh.")
        except Exception as e:
            print(f"Error loading file: {e}")

    def filter_users(self, condition):
        """Filter users based on a given condition using a lambda function."""
        return list(filter(condition, self.users))

    def sort_users_by_age(self, ascending=True):
        """Sort users by age in ascending or descending order."""
        self.users.sort(key=lambda u: u.age, reverse=not ascending)
        print(f"Users sorted by age {'ascending' if ascending else 'descending'}:")
        for user in self.users:
            print(user)

    def find_youngest_and_oldest(self):
        """Find the youngest and oldest users."""
        if not self.users:
            print("No users available.")
            return
        youngest = min(self.users, key=lambda u: u.age)
        oldest = max(self.users, key=lambda u: u.age)
        print(f"Youngest User: {youngest}")
        print(f"Oldest User: {oldest}")

    def group_users_by_age_range(self):
        """Group users into age ranges (e.g., 20-29, 30-39)."""
        if not self.users:
            print("No users available.")
            return
        age_groups = {}
        for user in self.users:
            age_range = (user.age // 10) * 10
            age_groups.setdefault(age_range, []).append(user)
        for age_start, users in age_groups.items():
            print(f"Age {age_start}-{age_start + 9}:")
            for user in users:
                print(f"  {user}")

    def list_all_users(self):
        """Display all users in a formatted table."""
        if not self.users:
            print("No users available.")
            return
        print(f"{'ID':<10} {'Name':<15} {'Age':<5}")
        print("-" * 30)
        for user in self.users:
            print(f"{user.user_id:<10} {user.name:<15} {user.age:<5}")

if __name__ == "__main__":
    system = SmartDataManagementSystem()
    system.load_from_file()

    while True:
        print("\n--- Smart Data Management System ---")
        print("1. Add User")
        print("2. Search User")
        print("3. Update User")
        print("4. Delete User")
        print("5. Analyze Ages")
        print("6. Filter Users by Age > 30")
        print("7. Sort Users by Age")
        print("8. Find Youngest and Oldest")
        print("9. Group Users by Age Range")
        print("10. List All Users")
        print("11. Plot Age Distribution")
        print("12. Exit")
        choice = input("Enter your choice: ")

        try:
            if choice == "1":
                user_id = input("Enter User ID: ")
                name = input("Enter Name: ")
                age = int(input("Enter Age: "))
                system.add_user(user_id, name, age)

            elif choice == "2":
                user_id = input("Enter User ID to Search: ")
                user = system.search_user(user_id)
                print(user)

            elif choice == "3":
                user_id = input("Enter User ID to Update: ")
                name = input("Enter New Name (Press Enter to Skip): ")
                age_input = input("Enter New Age (Press Enter to Skip): ")
                age = int(age_input) if age_input else None
                system.update_user(user_id, name if name else None, age)

            elif choice == "4":
                user_id = input("Enter User ID to Delete: ")
                system.delete_user(user_id)

            elif choice == "5":
                system.analyze_ages()

            elif choice == "6":
                filtered = system.filter_users(lambda u: u.age > 30)
                if filtered:
                    print("Users with Age > 30:")
                    for user in filtered:
                        print(user)
                else:
                    print("No users with age > 30 found.")

            elif choice == "7":
                order = input("Sort ascending? (y/n): ").lower() == 'y'
                system.sort_users_by_age(ascending=order)

            elif choice == "8":
                system.find_youngest_and_oldest()

            elif choice == "9":
                system.group_users_by_age_range()

            elif choice == "10":
                system.list_all_users()

            elif choice == "11":
                system.plot_age_distribution()

            elif choice == "12":
                print("Exiting. Goodbye!")
                break

            else:
                print("Invalid choice. Please try again.")

        except UserNotFoundError as e:
            print(f"Error: {e}")
        except ValueError:
            print("Error: Please enter a valid number for age.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")