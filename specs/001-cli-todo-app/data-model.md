# Data Model: Command-Line Todo Application

## Task Entity

### Attributes
- **id**: Integer
  - Unique identifier for the task
  - Auto-incremented for new tasks
  - Required field
- **title**: String
  - Title of the task
  - Required field
  - Minimum length: 1 character
- **description**: String (Optional)
  - Detailed description of the task
  - Optional field
  - Can be empty or null
- **completed**: Boolean
  - Completion status of the task
  - Default value: False
  - Required field

### Validation Rules
- Task title must not be empty or contain only whitespace
- Task ID must be unique within the current session
- Task ID must be a positive integer
- Task description, if provided, must not exceed 1000 characters

### State Transitions
- **Incomplete → Complete**: When user marks task as done
- **Complete → Incomplete**: When user marks task as not done
- **New Task**: Created with completed = False by default

## TaskList Entity

### Attributes
- **tasks**: List of Task objects
  - Collection of all tasks in the current session
  - Maintains insertion order
  - Provides methods for CRUD operations

### Validation Rules
- No duplicate task IDs allowed
- Task IDs must be sequential when auto-incremented
- Maximum of 1000 tasks allowed in memory (performance constraint)

### Operations
- **Add Task**: Creates new task with auto-incremented ID
- **Get Task**: Retrieves task by ID
- **Update Task**: Modifies existing task properties
- **Delete Task**: Removes task by ID
- **List Tasks**: Returns all tasks in the collection
- **Find Completed**: Returns all completed tasks
- **Find Incomplete**: Returns all incomplete tasks