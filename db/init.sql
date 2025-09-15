CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    nem VARCHAR(100),
    email VARCHAR(100) UNIQUE,
    carrer_area VARCHAR(100),
    availability TEXT
);

CREATE TABLE  IF NOT EXISTS jobs (
    id SERIAL PRIMARY KEY,
    title VARCHAR(200),
    company VARCHAR(200),
    link TEXT,
    area VARCHAR(100),
    published_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS tasks (
    id SERIAL PRIMARY KEY,
    activity TEXT,
    scheduled_at TIMESTAMP,
    user_id INT REFERENCES users(id) ON DELETE CASCADE
);