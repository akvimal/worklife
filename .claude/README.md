# Claude Code Documentation

This directory contains comprehensive documentation and context files to help Claude Code understand and work effectively with the Work Health Manager project.

## Documentation Files

### 1. `claude.md` - Main Project Context
**Purpose:** Primary reference for understanding the project

**Contents:**
- Project overview and architecture
- Technology stack and design patterns
- Coding conventions and standards
- Common tasks and workflows
- Configuration reference
- Quick reference guides

**When to reference:** Starting any new task, understanding project structure, general questions

### 2. `ui-guidelines.md` - UI Development Guide
**Purpose:** Complete guide to PyQt5 UI development in this project

**Contents:**
- PyQt5 widget patterns
- Signal/slot architecture
- QSS styling and theming
- Common widgets reference
- Threading and background tasks
- UI best practices

**When to reference:** Creating/modifying UI components, styling changes, adding widgets

### 3. `database-guide.md` - Database & Models Guide
**Purpose:** Database operations and Peewee ORM usage

**Contents:**
- Database architecture
- Model definitions
- CRUD operations
- Advanced queries and aggregation
- Transactions and best practices
- Common patterns and examples

**When to reference:** Database operations, creating models, writing queries, data persistence

### 4. `services-guide.md` - Services & Business Logic Guide
**Purpose:** Service layer patterns and implementation

**Contents:**
- Service architecture
- NotificationService usage
- ReminderService scheduling
- TimerService (Pomodoro)
- StatisticsService calculations
- Service communication patterns
- Thread safety guidelines

**When to reference:** Adding business logic, working with services, implementing features

### 5. `development-workflow.md` - Development Workflow
**Purpose:** Day-to-day development guidance

**Contents:**
- Setup and getting started
- Adding new features (step-by-step)
- Testing strategies
- Debugging techniques
- Building and distribution
- Performance optimization
- Code quality checklist

**When to reference:** Daily development tasks, debugging, building executables, troubleshooting

### 6. `settings.local.json` - Permission Settings
**Purpose:** Claude Code permissions configuration

**Contents:**
- Allowed bash commands
- Pre-approved operations
- Security settings

**When to reference:** Automatically used by Claude Code

## How to Use These Docs

### For Feature Development
1. Start with `claude.md` for project context
2. Reference `database-guide.md` if database changes needed
3. Reference `services-guide.md` for business logic
4. Reference `ui-guidelines.md` for UI components
5. Follow `development-workflow.md` for the implementation process

### For Bug Fixes
1. Check `development-workflow.md` debugging section
2. Reference specific guide based on bug location:
   - UI bugs → `ui-guidelines.md`
   - Database issues → `database-guide.md`
   - Service problems → `services-guide.md`

### For Code Understanding
1. `claude.md` for overall architecture
2. Specific guide for the component you're examining

### For Optimization
1. `development-workflow.md` performance section
2. `database-guide.md` for query optimization
3. `ui-guidelines.md` for UI performance

## Project Quick Facts

- **Language:** Python 3.8+
- **Framework:** PyQt5
- **Database:** SQLite + Peewee ORM
- **Architecture:** MVC with Service Layer
- **Platform:** Windows

## File Locations

**Application Data:**
- Database: `%APPDATA%\WorkHealthManager\workhealth.db`
- Config: `%APPDATA%\WorkHealthManager\config.json`

**Source Code:**
- Entry point: `src/main.py`
- Models: `src/models/`
- UI: `src/ui/`
- Services: `src/services/`
- Utils: `src/utils/`
- Styles: `resources/styles/`

## Key Concepts

### MVC Architecture
- **Models** (`src/models/`): Database layer with Peewee ORM
- **Views** (`src/ui/`): PyQt5 widgets and windows
- **Controllers** (`src/services/`): Business logic and coordination

### Signal/Slot Pattern
- Services emit signals when events occur
- UI widgets connect to signals via slots
- Loose coupling between components

### Configuration Management
- JSON-based configuration in AppData
- Accessed via `src/config.py` singleton
- Settings persisted automatically

### Database Layer
- SQLite for local storage
- Peewee ORM for queries
- Auto-initialization on first run

## Common Commands

```bash
# Activate venv
venv\Scripts\activate

# Run application
python src/main.py

# Build executable
pyinstaller --windowed --onefile src/main.py

# Install dependencies
pip install -r requirements.txt
```

## Documentation Maintenance

These documentation files should be updated when:
- New features are added
- Architecture changes
- New patterns are introduced
- Common problems are discovered
- Dependencies are updated

Keep documentation:
- Accurate and up-to-date
- Clear and concise
- Example-rich
- Searchable

## Getting Help

If you need assistance with:
- **Project setup:** See `development-workflow.md`
- **Understanding code:** See `claude.md` architecture section
- **UI development:** See `ui-guidelines.md`
- **Database work:** See `database-guide.md`
- **Services:** See `services-guide.md`
- **Debugging:** See `development-workflow.md` debugging section

## Notes

This documentation is designed to:
1. Provide complete context for AI assistants (Claude Code)
2. Serve as developer reference
3. Maintain consistency across codebase
4. Speed up onboarding and development

The more detailed and accurate these docs, the better Claude Code can assist with development tasks.
