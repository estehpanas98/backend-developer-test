-- Hapus database jika sudah ada untuk memulai dari awal (opsional)
DROP DATABASE IF EXISTS performance_management_db;

-- Buat database baru
CREATE DATABASE IF NOT EXISTS performance_management_db;

-- Gunakan database
USE performance_management_db;

-- Tabel Karyawan
CREATE TABLE employees (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) NOT NULL UNIQUE,
    department VARCHAR(100) NOT NULL,
    manager_id INT,
    hire_date DATE NOT NULL,
    `role` VARCHAR(100),
    is_deleted BOOLEAN DEFAULT FALSE, -- Untuk soft delete
    FOREIGN KEY (manager_id) REFERENCES employees(id) ON DELETE SET NULL
);

-- Tabel Siklus Review
CREATE TABLE review_cycles (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL UNIQUE,
    start_date DATE NOT NULL,
    end_date DATE NOT NULL,
    status ENUM('active', 'closed') NOT NULL
);

-- Tabel Review
CREATE TABLE reviews (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    reviewer_id INT NOT NULL,
    cycle_id INT NOT NULL,
    review_type ENUM('self', 'manager', 'peer') NOT NULL,
    status ENUM('draft', 'submitted') NOT NULL DEFAULT 'draft',
    submitted_date TIMESTAMP NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE,
    FOREIGN KEY (reviewer_id) REFERENCES employees(id) ON DELETE CASCADE,
    FOREIGN KEY (cycle_id) REFERENCES review_cycles(id) ON DELETE CASCADE,
    UNIQUE(employee_id, reviewer_id, cycle_id, review_type) -- Mencegah review duplikat
);

-- Tabel Skor
CREATE TABLE scores (
    id INT AUTO_INCREMENT PRIMARY KEY,
    review_id INT NOT NULL,
    criteria ENUM('technical', 'communication', 'leadership', 'goals') NOT NULL,
    score INT NOT NULL,
    comments TEXT,
    FOREIGN KEY (review_id) REFERENCES reviews(id) ON DELETE CASCADE,
    CONSTRAINT check_score_range CHECK (score BETWEEN 1 AND 10)
);

-- Tabel Goals (Tujuan Karyawan)
CREATE TABLE goals (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    cycle_id INT NOT NULL,
    description TEXT NOT NULL,
    target_date DATE,
    status ENUM('not_started', 'in_progress', 'completed') NOT NULL DEFAULT 'not_started',
    progress INT DEFAULT 0,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE,
    FOREIGN KEY (cycle_id) REFERENCES review_cycles(id) ON DELETE CASCADE,
    CONSTRAINT check_progress_range CHECK (progress BETWEEN 0 AND 100)
);

-- Tabel Pengguna (Untuk Autentikasi)
CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    employee_id INT NOT NULL,
    username VARCHAR(100) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    `role` ENUM('employee', 'manager', 'hr') NOT NULL,
    FOREIGN KEY (employee_id) REFERENCES employees(id) ON DELETE CASCADE
);

-- Tabel Audit Log untuk Perubahan Skor
CREATE TABLE score_audit_log (
    id INT AUTO_INCREMENT PRIMARY KEY,
    score_id INT NOT NULL,
    old_score INT,
    new_score INT,
    changed_by_user_id INT NOT NULL,
    change_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (score_id) REFERENCES scores(id) ON DELETE CASCADE,
    FOREIGN KEY (changed_by_user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- INDEXES UNTUK PERFORMA
CREATE INDEX idx_employee_department ON employees(department);
CREATE INDEX idx_reviews_employee_cycle ON reviews(employee_id, cycle_id);
CREATE INDEX idx_goals_employee_cycle ON goals(employee_id, cycle_id);