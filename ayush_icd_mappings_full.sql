-- SQL Database for Ayush to ICD Mapping

CREATE TABLE `ayush_icd_mappings` (
  `id` INT PRIMARY KEY AUTO_INCREMENT,
  `ayush_term` VARCHAR(255) NOT NULL,
  `ayush_system` VARCHAR(50) DEFAULT NULL,
  `modern_correlate` VARCHAR(255) DEFAULT NULL,
  `icd_10_code` VARCHAR(50) DEFAULT NULL,
  `icd_11_code` VARCHAR(50) DEFAULT NULL
);

-- Musculoskeletal Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Sandhigata Vata', 'Ayurveda', 'Osteoarthritis', 'M15-M19', 'FA00-FA02'),
('Amavata', 'Ayurveda', 'Rheumatoid Arthritis', 'M05, M06', 'FA20'),
('Gridhrasi', 'Ayurveda', 'Sciatica', 'M54.3', 'FB70.2'),
('Waja-ul-Mafasil', 'Unani', 'Joint Pain / Arthralgia', 'M25.5', 'ME94.0'),
('Kati Shula', 'Ayurveda', 'Low Back Pain', 'M54.5', 'FB70.0');

-- Gastrointestinal Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Amlapitta', 'Ayurveda', 'Gastritis / Hyperacidity', 'K29', 'DA42'),
('Atisara', 'Ayurveda', 'Diarrhoea / Dysentery', 'A09', '1A00-1A0Z'),
('Arsha / Bawaseer', 'Ayurveda/Unani', 'Hemorrhoids (Piles)', 'K64.9', 'DC60.Z'),
('Vibandha', 'Ayurveda', 'Constipation', 'K59.0', 'DD91.0'),
('Kamala / Manjal Kamalai', 'Ayurveda/Siddha', 'Jaundice', 'R17', 'ME00');

-- Respiratory Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Kasa / Surfa', 'Ayurveda/Unani', 'Cough', 'R05', 'MG21'),
('Tamaka Shwasa', 'Ayurveda', 'Bronchial Asthma', 'J45', 'CA23'),
('Pratishyaya', 'Ayurveda', 'Common Cold / Rhinitis', 'J00, J30', 'CA00 / CA09');

-- Skin Conditions
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Vicharchika', 'Ayurveda', 'Eczema / Dermatitis', 'L20-L30', 'EK90 / EC40'),
('Kitibha', 'Ayurveda', 'Psoriasis', 'L40', 'EA90.0'),
('Shvitra', 'Ayurveda', 'Vitiligo', 'L80', 'ED61'),
('Yuvana Pidaka', 'Ayurveda', 'Acne Vulgaris', 'L70.0', 'ED80.0');

-- General & Metabolic Conditions
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Jwara', 'Ayurveda', 'Fever (Unspecified)', 'R50.9', 'MG2A'),
('Pandu Roga', 'Ayurveda', 'Anaemia', 'D50', '3A00.0'),
('Madhumeha', 'Ayurveda', 'Type 2 Diabetes Mellitus', 'E11', '5A11'),
('Uchcha Raktachapa', 'Ayurveda', 'Essential Hypertension', 'I10', 'BA00.Z'),
('Medoroga', 'Ayurveda', 'Obesity', 'E66', '5B81.Z'),
('Shotha', 'Ayurveda', 'Edema / Swelling', 'R60.9', 'MG31');

-- Neurological & Mental Health
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Ardhavabhedaka', 'Ayurveda', 'Migraine', 'G43', '8A80.0'),
('Anidra', 'Ayurveda', 'Insomnia', 'G47.0', '7A80'),
('Shirashula', 'Ayurveda', 'Headache', 'R51', '8A80.Z');

-- Urinary & Women's Health
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Mutrakrichhra', 'Ayurveda', 'Dysuria / Painful Urination', 'R30.0', 'GB21.0'),
('Kashtartava', 'Ayurveda', 'Dysmenorrhea / Painful Periods', 'N94.6', 'GA34.1'),
('Shweta Pradara', 'Ayurveda', 'Leucorrhoea', 'N89.8', 'GA11.10');

-- Eye Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Netra Abhishyanda', 'Ayurveda', 'Conjunctivitis', 'H10', '9A60'),
('Abhishyanda', 'Unani', 'Keratitis / Eye Inflammation', 'H16', '9A62'),
('Timira', 'Ayurveda', 'Cataract', 'H25-H26', '9A50'),
('Linganashta', 'Ayurveda', 'Blindness / Visual Impairment', 'H54', '9B90');

-- Ear, Nose & Throat Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Karna Nada', 'Ayurveda', 'Tinnitus', 'H93.1', 'MB71.2'),
('Badhirya', 'Ayurveda', 'Hearing Loss', 'H91.9', 'MB80.Z'),
('Nasa Arsha', 'Ayurveda', 'Nasal Polyp', 'J33', 'CA24'),
('Galashotha', 'Ayurveda', 'Tonsillitis', 'J03', 'CA06.0');

-- Infectious Diseases
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Vishama Jwara', 'Ayurveda', 'Malaria', 'B50-B54', '1F40'),
('Masurika', 'Ayurveda', 'Chickenpox (Varicella)', 'B01', '1E90'),
('Basuri', 'Unani', 'Measles', 'B05', '1E91'),
('Shosha Roga', 'Ayurveda', 'Tuberculosis (Pulmonary)', 'A15-A16', '1B10');

-- Cardiovascular Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Hridroga', 'Ayurveda', 'Heart Disease (Unspecified)', 'I51.9', 'BA00'),
('Angina Hina Shwasa', 'Ayurveda', 'Angina Pectoris', 'I20', 'BA40'),
('Dil ka Dard', 'Unani', 'Ischemic Heart Disease', 'I25', 'BA41'),
('Hrid Shoola', 'Ayurveda', 'Chest Pain – Cardiac Origin', 'R07.2', 'MG30.1');

-- Neurological & Psychiatric Disorders (Extended)
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Apasmara', 'Ayurveda', 'Epilepsy', 'G40', '8A60'),
('Unmada', 'Ayurveda', 'Psychosis / Schizophrenia', 'F20', '6A20'),
('Chittodvega', 'Ayurveda', 'Anxiety Disorder', 'F41', '6B00'),
('Mansik Avsad', 'Ayurveda', 'Depression', 'F32', '6A70');

-- Pediatric Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Bal Shosha', 'Ayurveda', 'Childhood Malnutrition', 'E46', '5B54'),
('Kaphaja Kasa (Baal)', 'Ayurveda', 'Recurrent Childhood Cough', 'R05', 'MG21'),
('Phiranga', 'Unani', 'Congenital Syphilis', 'A50', '1C10'),
('Bala Graha Roga', 'Ayurveda', 'Pediatric Seizures / Convulsions', 'R56', '8A61');

-- Lifestyle & Endocrine Disorders
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Galaganda', 'Ayurveda', 'Goitre / Thyroid Enlargement', 'E04', '5A00'),
('Mandagni', 'Ayurveda', 'Metabolic Syndrome – impaired digestion & metabolism', 'E88.81', '5B80'),
('Kapha Meda Vriddhi', 'Ayurveda', 'Hyperlipidemia (High Cholesterol)', 'E78', '5C10'),
('Prameha (Madhumeha)', 'Siddha', 'Diabetes Mellitus (Type 2)', 'E11', '5A11');

-- Women’s Health (Extended)
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Artava Kshaya', 'Ayurveda', 'Oligomenorrhea (Infrequent Menstruation)', 'N91.3', 'GA34.2'),
('Rajonivritti Lakshana', 'Ayurveda', 'Menopausal Syndrome', 'N95.1', 'GA34.3'),
('Polycystic Ovarian Syndrome (Yonivyapad)', 'Ayurveda', 'Polycystic Ovarian Syndrome', 'E28.2', 'GA20.0'),
('Garbhasrava', 'Ayurveda', 'Recurrent Miscarriage / Spontaneous Abortion', 'O03', 'GB00');

-- Addictions & Mental Health (Extended)
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Madyapana Vyasan', 'Ayurveda', 'Alcohol Dependence / Addiction', 'F10.2', '6C40.2'),
('Dhumpana Vyasan', 'Ayurveda', 'Nicotine / Tobacco Dependence', 'F17.2', '6C4A.2'),
('Anidra Vyadhi (Chronic)', 'Ayurveda', 'Chronic Insomnia due to lifestyle stress', 'G47.0', '7A80'),
('Chinta Vyadhi', 'Ayurveda', 'Generalized Anxiety Disorder', 'F41.1', '6B00.0');

-- Obesity & Lifestyle-Related Complications
INSERT INTO `ayush_icd_mappings` (`ayush_term`, `ayush_system`, `modern_correlate`, `icd_10_code`, `icd_11_code`) VALUES
('Sthoulya', 'Ayurveda', 'Obesity – excessive body weight due to fat accumulation', 'E66', '5B81'),
('Raktagata Meda', 'Ayurveda', 'Atherosclerosis (Fat Deposits in Blood Vessels)', 'I70', 'BA80'),
('Aalasya', 'Ayurveda', 'Sedentary Lifestyle Syndrome / Fatigue', 'R53', 'MG22'),
('Mithya Ahara Janya Vyadhi', 'Ayurveda', 'Lifestyle Disease due to Unhealthy Diet', 'E66.9', '5B81.Z');
