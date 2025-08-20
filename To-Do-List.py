class Node:
    def __init__(self, data):
        self.data = data
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None
        self.size = 0

    def append(self, data):
        """Add data at the end"""
        new_node = Node(data)
        if not self.head:
            self.head = new_node
        else:
            current = self.head
            while current.next:
                current = current.next
            current.next = new_node
        self.size += 1

    def get_at_position(self, pos):
        """Get data at index (0-based)"""
        if pos < 0 or pos >= self.size:
            return None
        current = self.head
        index = 0
        while index < pos:
            current = current.next
            index += 1
        return current.data

    def delete_at_position(self, pos):
        """Delete node at index (0-based)"""
        if pos < 0 or pos >= self.size:
            return False
        if pos == 0:
            self.head = self.head.next
        else:
            current = self.head
            index = 0
            while index < pos - 1:
                current = current.next
                index += 1
            current.next = current.next.next
        self.size -= 1
        return True


class Task:
    def __init__(self, name):
        self.name = name  # Task description (string)
        self.complete = "incomplete"  # Status: "complete" or "incomplete"

    def __str__(self):
        return f"{self.name} - {self.complete}"


# ToDoList class (manages all tasks using LinkedList)
class ToDoList:
    def __init__(self, list_name="My Tasks"):
        self.list_name = list_name
        self.tasks = LinkedList()

    def add_task(self, task_name):
        task = Task(task_name)
        self.tasks.append(task)
        print(f'Task "{task_name}" added!')

    def complete_task(self, position):
        index = position - 1
        task = self.tasks.get_at_position(index)
        if task:
            task.complete = "complete"
            print(f'Task "{task.name}" marked as complete!')
            return True
        return False

    def remove_task(self, position):
        index = position - 1
        result = self.tasks.delete_at_position(index)
        if result:
            print(f"Task at position  {position} removed!")
        return result

    def view_all_tasks(self):
        print(f"\n{self.list_name}")
        print("=" * len(self.list_name))
        current = self.tasks.head
        count = 1
        while current:
            print(f"{count}. {current.data}")
            current = current.next
            count += 1

    # Test function provided
    # You'll need to include your LinkedList and Node classes from the lesson


def test_todo_list():
    """Test function to verify ToDoList functionality"""
    print("=== Testing To-Do List Implementation ===\n")
    todo = ToDoList("School Tasks")

    # Test adding tasks
    print("1. Adding tasks...")
    todo.add_task("Study for math exam")
    todo.add_task("Write history essay")
    todo.add_task("Submit science project")
    todo.add_task("Read chapter 5")

    # Test viewing all tasks
    print("\n2. Viewing all tasks:")
    todo.view_all_tasks()

    # Test completing tasks
    print("\n3. Completing some tasks...")
    todo.complete_task(2)  # Complete second task
    todo.complete_task(4)  # Complete fourth task

    # Test viewing after completion
    print("\n4. Viewing tasks after completion:")
    todo.view_all_tasks()

    # Test removing tasks
    print("\n5. Removing a task...")
    todo.remove_task(3)  # Remove third task
    todo.view_all_tasks()

    # Test edge cases
    print("\n6. Testing edge cases...")
    print("Trying to complete task at invalid position:")
    result = todo.complete_task(10)  # Position that doesn't exist
    print(f"Result: {result}")

    print("Trying to remove task at invalid position:")
    result = todo.remove_task(0)  # Invalid position (should be 1-indexed)
    print(f"Result: {result}")

    print("\n=== Test completed! ===")


if __name__ == "__main__":
    test_todo_list()

# Run the test
# tes
