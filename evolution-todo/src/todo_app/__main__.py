"""
Interactive mode for the CLI Todo Application.
Allows users to run multiple commands in a single session.
"""
import sys
import shlex
from .core.store import InMemoryTaskStore
from .cli.main import run_command


class InteractiveTodoApp:
    """Interactive CLI application that stays open for multiple commands."""

    def __init__(self):
        self.store = InMemoryTaskStore()
        self.running = True

    def parse_command(self, user_input):
        """Parse user input into command and arguments."""
        if not user_input.strip():
            return None, []

        try:
            # Use shlex to properly handle quoted arguments
            tokens = shlex.split(user_input.strip())
            command = tokens[0].lower()
            args = tokens[1:] if len(tokens) > 1 else []
            return command, args
        except ValueError:
            # Handle unbalanced quotes
            print("Error: Unbalanced quotes in command")
            return None, []

    def execute_command(self, command, args):
        """Execute the specified command with given arguments."""
        # Use the run_command function from main module
        success = run_command(self.store, command, args)
        if not success:
            # run_command already printed the error, but we don't want to exit
            pass

    def show_help(self):
        """Display help information."""
        help_text = """
Available commands:
  add "title" ["description"]    - Add a new task
  list                          - List all tasks
  update id "title" ["desc"]    - Update a task
  delete id                     - Delete a task
  complete id                   - Mark task as complete
  incomplete id                 - Mark task as incomplete
  help, ?                       - Show this help
  exit, quit                    - Exit the application
        """.strip()
        print(help_text)

    def run(self):
        """Run the interactive application loop."""
        print("Interactive Todo Application")
        print("Type 'help' for commands or 'exit' to quit")
        print()

        while self.running:
            try:
                user_input = input("> ").strip()

                if not user_input:
                    continue

                command, args = self.parse_command(user_input)

                if command is None:  # Error in parsing
                    continue

                if command in ['exit', 'quit']:
                    self.running = False
                    print("Goodbye!")
                elif command in ['help', '?']:
                    self.show_help()
                else:
                    self.execute_command(command, args)

            except KeyboardInterrupt:
                print("\nGoodbye!")
                break
            except EOFError:
                print("\nGoodbye!")
                break


def main():
    """Main entry point for the interactive application."""
    app = InteractiveTodoApp()
    app.run()


if __name__ == '__main__':
    main()