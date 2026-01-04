This project is a backend-focused Media Review System implemented as a command-line application (CLI).
It demonstrates key backend concepts such as layered architecture, database interaction, multithreading, and Redis caching.

The design is intentionally CLI-driven so that each feature can be tested independently using commands.

1. Architecture Overview

The project follows a layered backend architecture:

Model → Repository → Service → CLI

Project Structure
src/
├── model/            # Media models and abstractions
├── repositories/     # Raw SQL database access
├── services/         # Business logic for each command
├── cache.py          # Redis cache handling

database.py           # SQLite connection & initialization
media_review.py       # CLI entry point
media.db              # SQLite database (source of truth)
reviews.txt           # Bulk review input file
reset_redis.py        # Clears Redis cache


This separation ensures clean responsibilities, easy debugging, and scalability.

2. Layer Responsibilities
Model Layer (src/model/)

Defines media entities and abstractions

Keeps domain logic independent of storage and services

Repository Layer (src/repositories/)

Purpose:
Handles all direct database operations using raw SQL.

Responsibilities:

Interacts with SQLite (INSERT, SELECT, UPDATE)

Maintains data integrity and constraints

Isolates SQL logic from business rules

Key Files:

user_repository.py → user-related DB operations

media_repo.py → media-related DB operations

review_repositories.py → review insert and fetch logic

Service Layer (src/services/)

Purpose:
Implements business logic and application workflows.

Responsibilities:

Orchestrates repository calls

Applies business rules (reviews, recommendations, ratings)

Handles concurrency using threads

Coordinates Redis caching

Key Files:

review.py → add single review (DB + Redis)

bulk_review.py → bulk review processing (multithreaded)

recommend_media.py → recommendation logic

top_rated_media.py → rating aggregation

notify_users.py → latest review notifications

login_user.py, register_user.py → authentication logic

3. Core Design Assumptions

SQLite is the permanent storage (source of truth)

Redis is used only as a cache, never as primary storage

Reviews are uniquely identified by (user_id, media_id)

Raw SQL is used to demonstrate database fundamentals

The system continues to work even if Redis is unavailable

4. Redis Usage

Redis is used to cache review-related data for faster reads.

Pattern used: Cache-Aside Pattern

Write: Insert into SQLite → Cache in Redis

Read: Check Redis → Fallback to SQLite → Cache result

Redis cache can be cleared safely without data loss.

5. Running the Application

All commands are executed via:

python media_review.py [command]

6. CLI Commands & How to Test Them
🔹 Register User
python media_review.py --register NAME EMAIL PASSWORD


Example

python media_review.py --register Ansh ansh@gmail.com pass123


✔ Inserts user into users table

🔹 Login User
python media_review.py --login EMAIL PASSWORD


Example

python media_review.py --login ansh@gmail.com pass123


✔ Validates credentials against database

🔹 List All Media
python media_review.py --list


✔ Fetches all media from SQLite

🔹 Add Single Review (Multithreaded)
python media_review.py --review 1 2 5 "Amazing movie"


✔ Runs review insertion in a separate thread
✔ Inserts into reviews table
✔ Caches review in Redis

🔹 Bulk Review Upload
python media_review.py --bulk-review reviews.txt


reviews.txt format

user_id,media_id,rating,comment
1,1,5,Great movie
1,2,4,Good watch
2,1,3,Average


✔ Supports multiple users
✔ Uses multithreading
✔ Inserts reviews into DB + Redis

🔹 Recommend Media for User
python media_review.py --recommend 1


✔ Recommends media based on user reviews

🔹 Show Latest Review Notification
python media_review.py --notification 2


✔ Shows the most recent review for the media

🔹 Search Media by Title
python media_review.py --search KGF


✔ Searches media using title keyword

🔹 Show Top Rated Media Type
python media_review.py --top-rated