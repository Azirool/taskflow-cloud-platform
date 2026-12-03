
CREATE TABLE tasks (
    id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    description VARCHAR(1000) NOT NULL DEFAULT '',
    status VARCHAR(20) NOT NULL DEFAULT 'pending',

    CONSTRAINT valid_task_status
        CHECK (
            status IN (
                'pending',
                'in_progress',
                'completed'
            )
        )
);
