-- Run once in MySQL to create the database (adjust name to match DB_NAME in .env)
CREATE DATABASE IF NOT EXISTS sparctec_ecommerce
  CHARACTER SET utf8mb4
  COLLATE utf8mb4_unicode_ci;

-- Grant access if needed (replace user/password):
-- CREATE USER IF NOT EXISTS 'your_user'@'localhost' IDENTIFIED BY 'your_password';
-- GRANT ALL PRIVILEGES ON sparctec_ecommerce.* TO 'your_user'@'localhost';
-- FLUSH PRIVILEGES;
