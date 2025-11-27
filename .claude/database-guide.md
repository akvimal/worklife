# Database & Models Guide

## Overview

Work Health Manager uses **SQLite** for local data storage with **Peewee ORM** for database operations.

- **Database Location**: `%APPDATA%\WorkHealthManager\workhealth.db`
- **ORM**: Peewee (lightweight, easy to use)
- **Auto-initialization**: Database and tables created on first run

## Database Architecture

### Models

Four main models:

1. **Todo** (`src/models/todo.py`) - Task management
2. **HealthLog** (`src/models/health_log.py`) - Health activity tracking
3. **PomodoroSession** (`src/models/pomodoro_session.py`) - Timer sessions
4. **Settings** (`src/models/settings.py`) - Key-value configuration store

### BaseModel

All models inherit from `BaseModel` defined in `src/models/database.py`:

```python
from peewee import Model, SqliteDatabase

db = SqliteDatabase(None)  # Initialized later

class BaseModel(Model):
    class Meta:
        database = db
```

## Database Initialization

In `src/models/database.py`:

```python
def init_database():
    """Initialize database connection and create tables."""
    db_path = get_db_path()  # Gets %APPDATA%/WorkHealthManager/workhealth.db
    db.init(db_path)
    db.connect()

    # Create tables if they don't exist
    db.create_tables([Todo, HealthLog, PomodoroSession, Settings], safe=True)

def close_database():
    """Close database connection."""
    if not db.is_closed():
        db.close()
```

Called in `src/main.py` on startup and shutdown.

## Model Definitions

### Todo Model

```python
from peewee import CharField, TextField, DateTimeField, BooleanField, AutoField
from datetime import datetime

class Todo(BaseModel):
    id = AutoField()
    title = CharField(max_length=200)
    description = TextField(null=True)
    priority = CharField(max_length=20, default='medium')  # low, medium, high
    due_date = DateTimeField(null=True)
    completed = BooleanField(default=False)
    created_at = DateTimeField(default=datetime.now)
    completed_at = DateTimeField(null=True)

    class Meta:
        table_name = 'todos'
        indexes = (
            (('completed', 'due_date'), False),  # Composite index for queries
        )
```

### HealthLog Model

```python
class HealthLog(BaseModel):
    id = AutoField()
    log_type = CharField(max_length=50)  # water, break, posture, exercise
    value = IntegerField(default=1)
    notes = TextField(null=True)
    timestamp = DateTimeField(default=datetime.now)

    class Meta:
        table_name = 'health_logs'
        indexes = (
            (('log_type', 'timestamp'), False),
        )
```

### PomodoroSession Model

```python
class PomodoroSession(BaseModel):
    id = AutoField()
    session_type = CharField(max_length=20)  # work, short_break, long_break
    start_time = DateTimeField()
    end_time = DateTimeField(null=True)
    duration_minutes = IntegerField()
    completed = BooleanField(default=False)
    interrupted = BooleanField(default=False)

    class Meta:
        table_name = 'pomodoro_sessions'
```

### Settings Model

```python
class Settings(BaseModel):
    key = CharField(max_length=100, unique=True, primary_key=True)
    value = TextField()

    class Meta:
        table_name = 'settings'
```

## CRUD Operations

### Create (Insert)

```python
from src.models.todo import Todo
from datetime import datetime

# Single record
todo = Todo.create(
    title="Complete project",
    description="Finish all tasks",
    priority="high",
    due_date=datetime(2024, 12, 31)
)

# Alternative: build then save
todo = Todo(title="New task", priority="medium")
todo.save()  # INSERT
```

### Read (Select)

```python
# Get all
todos = Todo.select()

# Filter
active_todos = Todo.select().where(Todo.completed == False)

# Multiple conditions
high_priority_todos = Todo.select().where(
    (Todo.completed == False) &
    (Todo.priority == 'high')
)

# Order by
todos = Todo.select().order_by(Todo.due_date.asc())

# Limit
recent_todos = Todo.select().limit(10)

# Get single record
try:
    todo = Todo.get(Todo.id == 1)
except Todo.DoesNotExist:
    # Handle not found
    pass

# Get or None (safer)
todo = Todo.get_or_none(Todo.id == 1)
if todo:
    # Use todo
    pass
```

### Update

```python
# Update single record
todo = Todo.get(Todo.id == 1)
todo.title = "Updated title"
todo.save()  # UPDATE

# Bulk update
query = Todo.update(completed=True).where(Todo.priority == 'low')
query.execute()
```

### Delete

```python
# Delete single record
todo = Todo.get(Todo.id == 1)
todo.delete_instance()

# Bulk delete
query = Todo.delete().where(Todo.completed == True)
deleted_count = query.execute()
```

## Advanced Queries

### Date Filtering

```python
from datetime import datetime, timedelta

# Today's todos
today = datetime.now().date()
today_start = datetime.combine(today, datetime.min.time())
today_end = datetime.combine(today, datetime.max.time())

todos_today = Todo.select().where(
    (Todo.due_date >= today_start) &
    (Todo.due_date <= today_end)
)

# This week
week_start = today - timedelta(days=today.weekday())
week_end = week_start + timedelta(days=7)

todos_this_week = Todo.select().where(
    (Todo.due_date >= week_start) &
    (Todo.due_date < week_end)
)

# Overdue
overdue_todos = Todo.select().where(
    (Todo.completed == False) &
    (Todo.due_date < datetime.now())
)
```

### Aggregation

```python
from peewee import fn

# Count
total_todos = Todo.select().count()
completed_count = Todo.select().where(Todo.completed == True).count()

# Group by
from peewee import fn

priority_counts = (
    Todo
    .select(Todo.priority, fn.COUNT(Todo.id).alias('count'))
    .group_by(Todo.priority)
)

for item in priority_counts:
    print(f"{item.priority}: {item.count}")

# Sum
total_water = (
    HealthLog
    .select(fn.SUM(HealthLog.value))
    .where(HealthLog.log_type == 'water')
    .scalar()
)
```

### Joins (if needed)

```python
# If you have related models
# Example: if Todo had a user_id foreign key

from peewee import ForeignKeyField

class User(BaseModel):
    name = CharField()

class Todo(BaseModel):
    user = ForeignKeyField(User, backref='todos')
    title = CharField()

# Query with join
query = (
    Todo
    .select(Todo, User)
    .join(User)
    .where(User.name == 'John')
)

for todo in query:
    print(todo.title, todo.user.name)
```

## Transactions

Use transactions for multiple related operations:

```python
from src.models.database import db

with db.atomic():
    # All operations in this block are in a transaction
    # If any fails, all are rolled back

    todo1 = Todo.create(title="Task 1")
    todo2 = Todo.create(title="Task 2")
    todo3 = Todo.create(title="Task 3")

    # If this raises an exception, all creates are rolled back
    if some_condition:
        raise Exception("Rollback!")
```

### Manual Transaction Control

```python
db.begin()
try:
    # Operations
    todo = Todo.create(title="Task")
    log = HealthLog.create(log_type='break', value=1)

    db.commit()
except Exception as e:
    db.rollback()
    raise
```

## Common Patterns

### Settings Management

```python
from src.models.settings import Settings

# Get setting
def get_setting(key, default=None):
    setting = Settings.get_or_none(Settings.key == key)
    return setting.value if setting else default

# Set setting
def set_setting(key, value):
    Settings.replace(key=key, value=str(value)).execute()

# Usage
work_duration = get_setting('work_duration', 25)
set_setting('work_duration', 30)
```

### Daily Statistics

```python
from datetime import datetime, timedelta
from peewee import fn

def get_daily_stats(date=None):
    """Get statistics for a specific day."""
    if date is None:
        date = datetime.now().date()

    day_start = datetime.combine(date, datetime.min.time())
    day_end = datetime.combine(date, datetime.max.time())

    # Count completed todos
    todos_completed = (
        Todo
        .select()
        .where(
            (Todo.completed_at >= day_start) &
            (Todo.completed_at <= day_end)
        )
        .count()
    )

    # Water intake
    water_intake = (
        HealthLog
        .select(fn.SUM(HealthLog.value))
        .where(
            (HealthLog.log_type == 'water') &
            (HealthLog.timestamp >= day_start) &
            (HealthLog.timestamp <= day_end)
        )
        .scalar() or 0
    )

    # Pomodoro sessions
    pomodoro_sessions = (
        PomodoroSession
        .select()
        .where(
            (PomodoroSession.start_time >= day_start) &
            (PomodoroSession.start_time <= day_end) &
            (PomodoroSession.completed == True)
        )
        .count()
    )

    return {
        'todos_completed': todos_completed,
        'water_intake': water_intake,
        'pomodoro_sessions': pomodoro_sessions
    }
```

### Recent Activity Log

```python
def get_recent_health_logs(limit=10):
    """Get recent health logs."""
    return (
        HealthLog
        .select()
        .order_by(HealthLog.timestamp.desc())
        .limit(limit)
    )

# Usage
for log in get_recent_health_logs():
    print(f"{log.timestamp}: {log.log_type} - {log.value}")
```

## Best Practices

### 1. Use get_or_none for Safety

Don't:
```python
try:
    todo = Todo.get(Todo.id == id)
except Todo.DoesNotExist:
    todo = None
```

Do:
```python
todo = Todo.get_or_none(Todo.id == id)
```

### 2. Close Queries When Done

Queries are iterators. If you need the data multiple times, convert to list:

```python
# Bad - iterates twice
todos = Todo.select()
count = len(todos)  # First iteration
for todo in todos:  # Second iteration - won't work!
    pass

# Good
todos = list(Todo.select())
count = len(todos)
for todo in todos:
    pass
```

### 3. Use Indexes for Performance

In model definition:
```python
class Todo(BaseModel):
    # ... fields ...

    class Meta:
        table_name = 'todos'
        indexes = (
            (('completed', 'due_date'), False),  # Composite index
        )
```

### 4. Avoid N+1 Queries

Bad:
```python
todos = Todo.select()
for todo in todos:
    # N+1 query problem if accessing related data
    pass
```

Good:
```python
# Use prefetch or join for related data
todos = list(Todo.select())  # Single query
```

### 5. Handle Null Values

```python
# Fields that can be null
due_date = DateTimeField(null=True)

# Check before using
if todo.due_date:
    print(todo.due_date.strftime('%Y-%m-%d'))
```

### 6. Use Atomic for Related Operations

```python
with db.atomic():
    todo = Todo.create(title="Task")
    HealthLog.create(log_type='task_created', value=1)
```

## Migration Strategy

Currently no formal migrations. Changes to schema:

1. **Adding Field**: Just add to model, set `null=True` or `default`
2. **Removing Field**: Remove from model (old data stays in DB but unused)
3. **Renaming Field**: Add new field, migrate data manually, remove old

For complex migrations:
```python
from playhouse.migrate import migrate, SqliteMigrator

migrator = SqliteMigrator(db)

# Add field
from peewee import CharField
migrate(
    migrator.add_column('todos', 'new_field', CharField(default=''))
)

# Drop field
migrate(
    migrator.drop_column('todos', 'old_field')
)
```

## Debugging

### Enable SQL Logging

```python
import logging

logger = logging.getLogger('peewee')
logger.addHandler(logging.StreamHandler())
logger.setLevel(logging.DEBUG)

# Now all SQL queries will be printed
```

### Inspect Database

Use SQLite browser or command line:
```bash
sqlite3 %APPDATA%\WorkHealthManager\workhealth.db

.tables                    # List tables
.schema todos             # Show table schema
SELECT * FROM todos;      # Query data
```

### Common Issues

1. **Table doesn't exist**: Run `init_database()` or check `create_tables()` call
2. **Field not found**: Check model definition matches DB schema
3. **Locked database**: Close all connections, ensure only one app instance
4. **Integrity error**: Violating unique constraint or foreign key
5. **Type error**: Check field types match data types

## Quick Reference

### Field Types

```python
from peewee import *

CharField(max_length=255)         # VARCHAR
TextField()                       # TEXT
IntegerField()                   # INTEGER
FloatField()                     # REAL
BooleanField()                   # INTEGER (0 or 1)
DateTimeField()                  # TIMESTAMP
DateField()                      # DATE
TimeField()                      # TIME
AutoField()                      # Auto-incrementing integer (primary key)
ForeignKeyField(Model)           # Foreign key reference
```

### Field Options

```python
field = CharField(
    max_length=100,
    null=True,              # Allow NULL
    default='value',        # Default value
    unique=True,           # Unique constraint
    index=True,            # Create index
    primary_key=True,      # Primary key
    help_text='Help'       # Documentation
)
```

### Query Operators

```python
==  # Equal
!=  # Not equal
<   # Less than
<=  # Less than or equal
>   # Greater than
>=  # Greater than or equal
<<  # IN (e.g., Todo.priority << ['high', 'medium'])
>>  # IS NULL / IS NOT NULL
%   # LIKE
**  # ILIKE (case-insensitive LIKE)
&   # AND
|   # OR
~   # NOT
```

### Common Functions

```python
from peewee import fn

fn.COUNT(field)
fn.SUM(field)
fn.AVG(field)
fn.MIN(field)
fn.MAX(field)
fn.DISTINCT(field)
fn.NOW()
fn.DATE(field)
fn.YEAR(field)
```
