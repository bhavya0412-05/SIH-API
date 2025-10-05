-- NAMASTE/ICD-11 TM2 Mapping Database Schema
-- This file contains the database structure for the mapping system

CREATE DATABASE IF NOT EXISTS namaste_icd11;
USE namaste_icd11;

-- Main mappings table
CREATE TABLE IF NOT EXISTS mappings (
    id INT AUTO_INCREMENT PRIMARY KEY,
    namaste_code VARCHAR(50),
    namaste_name VARCHAR(255),
    icd11_code VARCHAR(50),
    icd11_name VARCHAR(255),
    system_type ENUM('NAMASTE', 'ICD-11', 'TM2', 'HYBRID') DEFAULT 'HYBRID',
    description TEXT,
    category VARCHAR(100),
    subcategory VARCHAR(100),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    -- Indexes for better performance
    INDEX idx_namaste_code (namaste_code),
    INDEX idx_icd11_code (icd11_code),
    INDEX idx_system_type (system_type),
    INDEX idx_created_at (created_at)
);

-- Sample data for testing (remove in production)
INSERT INTO mappings (namaste_code, namaste_name, icd11_code, icd11_name, system_type, description, category, subcategory) VALUES
('NAM001', 'Ashwagandha for Stress Relief', 'QE10', 'Stress-related disorders', 'NAMASTE', 'Traditional use of Ashwagandha for managing stress and anxiety', 'Mental Health', 'Stress Management'),
('NAM002', 'Turmeric for Inflammation', 'FA20.0', 'Inflammatory conditions', 'NAMASTE', 'Anti-inflammatory properties of turmeric in traditional medicine', 'Inflammatory Conditions', 'Natural Anti-inflammatory'),
('NAM003', 'Neem for Skin Conditions', 'EK90', 'Skin disorders, unspecified', 'NAMASTE', 'Traditional use of neem for various skin conditions', 'Dermatology', 'Skin Care'),
('NAM004', 'Brahmi for Memory Enhancement', 'MB23.4', 'Memory impairment', 'NAMASTE', 'Cognitive enhancement properties of Brahmi', 'Neurology', 'Cognitive Health'),
('NAM005', 'Triphala for Digestive Health', 'DD90', 'Digestive system disorder, unspecified', 'NAMASTE', 'Traditional digestive tonic and cleanser', 'Gastroenterology', 'Digestive Aid'),
('ICD001', 'Essential Hypertension', '1A00', 'Essential hypertension', 'ICD-11', 'High blood pressure without known cause', 'Cardiovascular', 'Hypertension'),
('ICD002', 'Type 2 Diabetes Mellitus', '5A11', 'Type 2 diabetes mellitus', 'ICD-11', 'Non-insulin dependent diabetes', 'Endocrine', 'Diabetes'),
('ICD003', 'Migraine without Aura', '8A80.0', 'Migraine without aura', 'ICD-11', 'Recurrent headache disorder', 'Neurology', 'Headache Disorders'),
('TM001', 'Panchakarma Therapy', 'QC25.1', 'Traditional medicine intervention', 'TM2', 'Ayurvedic detoxification and rejuvenation therapy', 'Traditional Medicine', 'Panchakarma'),
('TM002', 'Acupuncture Treatment', 'QC25.2', 'Acupuncture', 'TM2', 'Traditional Chinese medicine needle therapy', 'Traditional Medicine', 'Acupuncture'),
('HYB001', 'Yoga Therapy for Back Pain', 'FA92.2Z', 'Low back pain, unspecified', 'HYBRID', 'Integration of traditional yoga with modern pain management', 'Musculoskeletal', 'Back Pain'),
('HYB002', 'Meditation for Anxiety', 'QE82', 'Anxiety disorders', 'HYBRID', 'Mindfulness meditation as complementary therapy', 'Mental Health', 'Anxiety Management'),
('NAM006', 'Giloy for Immunity', 'QE30', 'Immune system disorders', 'NAMASTE', 'Immunomodulatory effects of Tinospora cordifolia', 'Immunology', 'Immune Support'),
('NAM007', 'Arjuna for Heart Health', '1A05', 'Cardiovascular disease, unspecified', 'NAMASTE', 'Cardioprotective properties of Terminalia arjuna', 'Cardiovascular', 'Heart Health'),
('NAM008', 'Shankhpushpi for Mental Clarity', 'MB24.1', 'Cognitive impairment', 'NAMASTE', 'Nootropic effects for mental clarity and focus', 'Neurology', 'Cognitive Enhancement');

-- Create indexes for full-text search
ALTER TABLE mappings ADD FULLTEXT(namaste_name, icd11_name, description);

-- View to get mapping statistics
CREATE VIEW mapping_stats AS
SELECT 
    system_type,
    COUNT(*) as count,
    MIN(created_at) as first_entry,
    MAX(updated_at) as last_updated
FROM mappings 
GROUP BY system_type;

-- View for search functionality
CREATE VIEW searchable_mappings AS
SELECT 
    id,
    namaste_code,
    namaste_name,
    icd11_code,
    icd11_name,
    system_type,
    description,
    category,
    subcategory,
    created_at,
    updated_at,
    CONCAT_WS(' ', namaste_code, namaste_name, icd11_code, icd11_name, description) as search_text
FROM mappings;
