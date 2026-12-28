# BandungPy Mini Pycon
bandungpy mini pycon website

## Requirements
- python 3.14
- uv 0.14

## Installation
- install depedencies `uv sync`
- run database migration `uv run alembic upgrade head`
- run app `uv run fastapi dev`
- open on browser [http://127.0.0.1:8000](http://127.0.0.1:8000)

## Static Analysis and Testing
make sure the code pass all of this
- `uv run ruff format` (code formating)
- `uv run ruff check` (linting)
- `uv run pyrefly check` (typechecking)
- `uv run pytest . -n auto` (testing,
add/update the testing if you add/update api or pages)

## Project Structure
- api/ (rest api endpoint)
  - routes/ (rest api route)
  - schemas/ (pydantic schemas for response shape)
- core/ (code that shared and used by all modules)
- migrations/ (alembic migrations)
- models/ (SQLModel data models, named based on it's table)
  - todo.py (Todo table)
  - ...
- pages/ (routes that serving html page, it structure by it prefix)
  - todo.py (all pages with prefix /todo)
  - call_for_speaker.py (all pages with prefix /call-for-speaker)
  - ...
- repository/ (CRUD function to read data, it named based on it's data)
  - todo.py (CRUD related to todo)
  - contacts.py (CRUD related to contacts)
  - ...
- skills/ (LLM reusable skill)
- static/ (CSS, JS and Image)
  - styles/ (all css file. It named based on html file who using it except styles.css)
    - styles.css (global style)
    - index.css (css style for index.html)
    - todo.css (css style for todo.html)
    - ...
- templates/ (html file, all html file named after the page it served, every html file can only used styles.css and {paged_name}.css in order to reduce css collision)
  - index.html (page /)
  - todo.html (page /todo)
  - todo_detail.html (page /todo/{id})
  - ...
  - layout/ (contain reusable layout)
  - partials/ (reusable component, also include htmx html response)
- tests/ (testing. testing named based on it's page (test_{page_name}.py))
- main.py (server entry point)
- settings.py (read environtment variable / .env)

## App Metadata
see [App Metadata](./skills/app-metadata.md)

