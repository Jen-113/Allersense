# AllerSense – Smart Food Allergen Detection

## 1. Project Overview

**AllerSense** is an AI-assisted food ingredient analysis application designed to help users identify potential allergens in packaged food products.

The application aims to analyse food ingredient labels using image processing, Optical Character Recognition (OCR), text processing and allergen matching techniques.

Users will be able to create an allergy profile, upload an image of a packaged food ingredient label and receive information about potential allergen matches based on their selected allergies.

The system follows a modular architecture in which image processing, OCR extraction, ingredient analysis and allergen detection are developed as separate components and integrated into a unified application.

**Project Domain:** Artificial Intelligence and Machine Learning

**Project Type:** Academic Capstone Project

---

## 2. Problem Statement

People with food allergies often find it difficult and time-consuming to manually inspect packaged food ingredient labels.

Ingredient lists may contain small text, unfamiliar ingredient names, additives and precautionary statements such as "May contain". These factors can make it difficult for users to identify ingredients that may be associated with their allergies.

Furthermore, manually checking multiple products can be inconvenient and may increase the possibility of overlooking relevant information.

Therefore, AllerSense aims to develop an AI-assisted application that extracts ingredient information from food-label images, processes the extracted text and identifies potential allergen matches based on the user's allergy profile.

---

## 3. Project Objectives

The primary objective is to develop an application that analyses packaged-food ingredient labels and identifies potential allergens.

The specific objectives are:

1. **Image Acquisition:** Allow users to upload or capture photographs of packaged-food ingredient labels.

2. **Text Extraction:** Extract ingredient information from uploaded images using Optical Character Recognition (OCR).

3. **Image Preprocessing:** Apply image-processing techniques to prepare images for improved text recognition.

4. **Ingredient Processing:** Clean, separate and normalize extracted ingredient names.

5. **Allergen Identification:** Compare processed ingredients against a predefined allergen knowledge base.

6. **Profile-Based Matching:** Identify potential allergen matches based on the user's selected allergy preferences.

7. **Warning Identification:** Identify relevant allergen declarations and precautionary statements.

8. **Result Presentation:** Display potential matches and relevant warnings through an understandable user interface.

---

## 4. Key Features

### Currently Implemented

- Multi-page Streamlit web application.
- Home page introducing the AllerSense application.
- Allergy Profile page with user-name input.
- Multiple allergy selection using a multiselect interface.
- Food Scanner page with image upload functionality.
- JPG, JPEG and PNG image support in the frontend.
- Uploaded food-label image preview.
- Scan History page interface.
- Git and GitHub-based version control.

### Under Development / Planned

- OCR-based ingredient text extraction.
- Image preprocessing and enhancement.
- Ingredient cleaning and normalization.
- Allergen knowledge base.
- Direct and related allergen matching.
- User-specific allergen detection.
- Identification of precautionary allergen statements.
- Permanent storage of user profiles and scan history.
- Cloud-based image storage and analytics.
- Final allergen analysis and result presentation.

---

## 5. Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12.4 | Main frontend development environment |
| Python 3.14 | Environment used for the OCR development module |
| Streamlit 1.68.0 | Frontend and interactive web application |
| OpenCV | Image processing and preprocessing |
| Tesseract OCR 5.5.3 | Optical Character Recognition |
| Pytesseract | Python interface for Tesseract OCR |
| Pillow (PIL) | Image handling and processing |
| Pandas | Data manipulation and processing |
| VS Code | Development environment |
| Git | Version control |
| GitHub | Source-code hosting and team collaboration |
| MySQL | Planned database for user profiles and scan history |
| Google Cloud Storage | Planned cloud storage for uploaded images |
| BigQuery | Planned analytical data processing |
| Looker Studio | Planned data visualization and dashboards |

**Note:** Technologies listed as planned have not yet been integrated into the application.

---

## 6. System Architecture and Workflow

AllerSense follows a modular, sequential data-processing architecture.

### Proposed Workflow

1. **User Input**
   - User selects relevant allergies.
   - User uploads a food ingredient-label image.

2. **Streamlit Frontend**
   - Accepts user inputs.
   - Handles image uploads.
   - Displays application outputs.

3. **Image Processing and OCR**
   - Loads the uploaded image.
   - Applies preprocessing techniques.
   - Extracts ingredient text using Tesseract OCR.

4. **Ingredient Analysis**
   - Cleans extracted text.
   - Separates individual ingredients.
   - Normalizes ingredient names.

5. **Allergen and Profile Matching**
   - Compares processed ingredients with the allergen knowledge base.
   - Checks the user's allergy preferences.
   - Identifies potential direct and related matches.

6. **Result Display**
   - Presents potential allergen matches.
   - Highlights relevant precautionary statements.
   - Communicates unclear or incomplete information.

### Workflow Representation

```text
              USER
                |
       Selects Allergy Profile
       Uploads Food Label Image
                |
                v
        STREAMLIT FRONTEND
                |
                v
      IMAGE PROCESSING + OCR
                |
                v
       INGREDIENT ANALYSIS
                |
                v
     ALLERGEN / PROFILE MATCHING
                |
                v
          RESULT DISPLAY
```

Each component is designed to perform a separate responsibility, making independent development, testing and integration easier.

---

## 7. Project Folder Structure

The main project directory is organised as follows:

```text
AllerSense/
│
├── frontend/
│   ├── app.py
│   │
│   └── pages/
│       ├── 1_Home.py
│       ├── 2_Allergy_Profile.py
│       ├── 3_Food_Scanner.py
│       └── 4_Scan_History.py
│
├── integration/
│
├── cloud/
│
├── dashboards/
│
├── tests/
│
├── sample_data/
│
├── README.md
│
├── requirements.txt
│
└── .gitignore
```

### Folder Description

| Folder / File | Description |
|---|---|
| `frontend/` | Contains the Streamlit application. |
| `frontend/pages/` | Contains the individual application pages. |
| `integration/` | Intended for connecting the different project modules. |
| `cloud/` | Reserved for future cloud storage and service integration. |
| `dashboards/` | Reserved for future analytics and visualization. |
| `tests/` | Contains application and module testing files. |
| `sample_data/` | Stores sample data used during development and testing. |
| `requirements.txt` | Lists Python dependencies. |
| `.gitignore` | Specifies files and folders excluded from Git tracking. |
| `README.md` | Contains project documentation. |

The OCR development module and its sample-label collection are maintained by the OCR team member and will be incorporated into the integrated project structure.

---

## 8. Installation and Setup Instructions

Follow the steps below to set up and run the frontend application locally.

### Prerequisites

Ensure that the following software is installed:

- Python 3.12.4
- Visual Studio Code
- Git
- Tesseract OCR (required for the OCR module)

### Step 1: Clone the Repository

Open the terminal and execute:

```bash
git clone https://github.com/MSDiya/AllerSense.git
```

Navigate to the project directory:

```bash
cd AllerSense
```

### Step 2: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 3: Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

If the dependency file is not yet populated, the current frontend can be set up using:

```bash
pip install streamlit==1.68.0
```

Install additional libraries when required by the integrated modules.

### Step 5: Run the Application

Execute:

```bash
python -m streamlit run frontend/app.py
```

The application will be available locally at:

```text
http://localhost:8501
```

Open the URL in a web browser to access AllerSense.

---

## 9. How to Run the OCR Module

The OCR module uses OpenCV, Tesseract OCR and Pytesseract to extract text from food ingredient-label images.

### Prerequisites

Install the required Python libraries:

```bash
pip install opencv-python pillow pandas pytesseract
```

Install Tesseract OCR separately and ensure that its executable is accessible through the system PATH.

Verify the installation:

```bash
tesseract --version
```

### OCR Processing Workflow

1. Load the food-label image using OpenCV.
2. Inspect the image dimensions and colour channels.
3. Convert the image into grayscale.
4. Resize the image while preserving its proportions.
5. Apply denoising techniques.
6. Apply thresholding where appropriate.
7. Pass the processed image to Tesseract OCR.
8. Extract and inspect the recognised text.

### OCR Execution

The OCR module is being developed separately. Once its entry-point Python script is added to the integrated repository, execute it using:

```bash
python path/to/ocr_script.py
```

Replace `path/to/ocr_script.py` with the actual location and filename of the OCR script.

**Note:** The exact OCR execution command depends on the final script structure provided by the OCR module developer. Preprocessing techniques may produce different results depending on image quality and label characteristics.

---

## 10. Current Implementation Status

The project is being developed module by module.

### Completed

- Python development environments configured.
- Streamlit frontend application created.
- Four application pages developed.
- User-name input and allergy-selection interface implemented.
- Food-label image upload and preview functionality implemented.
- Git repository initialised and connected to GitHub.
- Twenty-one sample food ingredient-label images collected and loaded successfully by the OCR module.
- Initial OCR extraction performed.
- Image preprocessing experiments conducted using grayscale conversion, resizing, denoising and thresholding.
- Initial ingredient text cleaning and normalization work started.

### Ongoing

- Improving OCR extraction quality.
- Evaluating different image preprocessing techniques.
- Refining ingredient extraction and normalization.
- Developing the allergen knowledge base.
- Implementing allergen identification and profile matching.
- Integrating the individual modules.

### Pending / Planned

- Complete end-to-end integration.
- Permanent user-profile storage using MySQL.
- Scan-history database integration.
- Google Cloud Storage integration.
- BigQuery-based analytics.
- Looker Studio dashboard development.
- Comprehensive testing and validation.
- Final result presentation and warning mechanisms.

**Current Status:** The frontend and initial OCR/image-processing components have been developed independently. Complete system integration and allergen-matching functionality remain under development.

---

## 11. Future Improvements

The following improvements are planned for future development:

1. **Improved OCR Accuracy:** Enhance text extraction for blurry, low-resolution and unevenly illuminated food labels.

2. **Ingredient Knowledge Base:** Expand the database with allergen names, ingredient variations, synonyms and related ingredients.

3. **Advanced Allergen Matching:** Improve identification of direct and related allergen matches.

4. **Precautionary Statement Detection:** Distinguish direct ingredient declarations from statements such as "May contain".

5. **Database Integration:** Store user allergy profiles and previous scan records using MySQL.

6. **Cloud Storage:** Use Google Cloud Storage for managing uploaded food-label images.

7. **Data Analytics:** Use BigQuery to analyse relevant application data.

8. **Dashboard Development:** Develop visual dashboards using Looker Studio.

9. **Multilingual Support:** Explore ingredient-label processing across multiple languages.

10. **Improved User Experience:** Provide clearer warnings, explanations and feedback when images or extracted text are unclear.

11. **Comprehensive Testing:** Evaluate the system using a larger and more diverse collection of packaged-food labels.

---

## 12. Team Members and Responsibilities

The project is developed by a team of three members.

| Team Member | Register Number | Primary Responsibility |
|---|---|---|
| Diya Moharkonda Srinivasan | 2562138 | Frontend development, application design, system architecture, cloud and dashboard integration planning |
| S. Antoinette Jennifer | 2562164 | Image processing, OCR implementation and ingredient text extraction |
| Waluscha Singh | 2562179 | Allergen detection, ingredient matching and related processing |

### Team Collaboration

The project follows a modular development approach in which each team member works on a specific component.

- The frontend module handles user interaction and application functionality.
- The OCR module processes food-label images and extracts ingredient text.
- The allergen-detection module identifies potential allergen matches.

The modules will be integrated to form a unified application.

---

## 13. Safety and Limitations

AllerSense is intended to assist users in reviewing packaged-food ingredient information. It is not a medical diagnostic tool and cannot guarantee that a food product is safe for an individual.

OCR may fail to recognise unclear, obscured or incorrectly printed text. Allergen matching may also be limited by the completeness of the ingredient knowledge base.

Users should always verify the original packaging, allergen declarations and relevant precautionary statements. Unclear or incomplete information must not be interpreted as confirmation that a product is allergen-free.

---

## 14. Conclusion

AllerSense aims to combine image processing, Optical Character Recognition, ingredient analysis and allergen identification into a single application.

The project has established its frontend foundation and initiated the image-to-text processing pipeline. The next development stages will focus on improving extraction quality, implementing allergen matching, integrating the individual modules and developing data-storage and analytics capabilities.

The ultimate goal is to make packaged-food ingredient analysis more convenient, understandable and accessible for users.

---

**Project Name:** AllerSense – Smart Food Allergen Detection

**Developed at:** CHRIST (Deemed to be University), Kengeri Campus

**Department:** Department of ADSE

**Class:** 4BTCSAIML – C